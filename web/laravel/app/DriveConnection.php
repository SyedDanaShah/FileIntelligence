<?php

namespace App;

use Illuminate\Http\Request;
use Illuminate\Support\Facades\Http;
use Illuminate\Support\Str;

class DriveConnection
{
    private function redirectUri(): string
    {
        return rtrim(config('app.url'), '/').'/oauth/callback';
    }

    public function connect(Request $request)
    {
        abort_unless(config('drive.id') && config('drive.secret'), 503);
        $state = Str::random(48);
        $request->session()->put('oauth_state', $state);

        return redirect()->away('https://accounts.google.com/o/oauth2/v2/auth?'.http_build_query([
            'client_id' => config('drive.id'),
            'redirect_uri' => $this->redirectUri(),
            'response_type' => 'code',
            'scope' => 'https://www.googleapis.com/auth/drive.metadata.readonly',
            'state' => $state,
            'access_type' => 'online',
        ]));
    }

    public function callback(Request $request)
    {
        $state = $request->session()->pull('oauth_state');
        $received = $request->query('state');
        abort_unless(is_string($state) && is_string($received) && hash_equals($state, $received), 403);
        $code = $request->query('code');
        if (!is_string($code) || !$code) {
            return redirect('/')->withErrors(['Drive authorization was cancelled.']);
        }

        try {
            $token = Http::asForm()->withoutRedirecting()->timeout(10)
                ->post('https://oauth2.googleapis.com/token', [
                    'code' => $code,
                    'client_id' => config('drive.id'),
                    'client_secret' => config('drive.secret'),
                    'redirect_uri' => $this->redirectUri(),
                    'grant_type' => 'authorization_code',
                ])->throw()->json();
            if (empty($token['access_token'])) {
                throw new \RuntimeException();
            }
        } catch (\Exception) {
            return redirect('/')->withErrors(['Could not connect. Check the OAuth client and callback URL.']);
        }

        $request->session()->regenerate();
        $request->session()->put([
            'drive_token' => $token['access_token'],
            'expires' => time() + (int) ($token['expires_in'] ?? 3600) - 30,
        ]);

        return redirect('/');
    }

    public function disconnect(Request $request)
    {
        $request->session()->invalidate();
        $request->session()->regenerateToken();

        return redirect('/');
    }
}
