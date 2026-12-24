<?php

use App\ReviewController;
use Illuminate\Support\Facades\Route;

Route::get('/', [ReviewController::class, 'index']);
Route::post('/candidates', [ReviewController::class, 'candidates']);
Route::post('/digest', [ReviewController::class, 'digest']);
Route::post('/scan', [ReviewController::class, 'scan']);
