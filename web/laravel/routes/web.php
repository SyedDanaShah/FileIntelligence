<?php

use App\DriveConnection;
use App\ReviewController;
use Illuminate\Support\Facades\Route;

Route::get('/', [ReviewController::class, 'index']);
Route::post('/scan', [ReviewController::class, 'scan']);
Route::post('/connect', [DriveConnection::class, 'connect']);
Route::get('/oauth/callback', [DriveConnection::class, 'callback']);
Route::post('/disconnect', [DriveConnection::class, 'disconnect']);
