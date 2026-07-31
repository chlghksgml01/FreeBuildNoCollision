@echo off
setlocal EnableExtensions EnableDelayedExpansion
title FreeBuild No Collision - Install
set "MODDIR=%~dp0"
for %%I in ("%MODDIR%..\..\Content\Paks") do set "GAMEPAKS=%%~fI"

echo ==============================================
echo  FreeBuild No Collision - Installer
echo ==============================================
echo.

if not exist "!GAMEPAKS!\WS-WindowsNoEditor.pak" (
  echo [ERROR] Soulmask Paks folder not found.
  echo Looked in:
  echo   !GAMEPAKS!
  echo.
  pause
  exit /b 1
)

if not exist "%MODDIR%OverlayPaks\WS-WindowsNoEditor_2_P.pak" (
  echo [ERROR] Overlay pak missing.
  echo Expected:
  echo   %MODDIR%OverlayPaks\WS-WindowsNoEditor_2_P.pak
  echo.
  echo Build/cook the collision overlay first, then rerun this installer.
  pause
  exit /b 1
)

echo Installing to:
echo   !GAMEPAKS!
echo.

copy /Y "%MODDIR%OverlayPaks\WS-WindowsNoEditor_2_P.pak" "!GAMEPAKS!\" >nul
if errorlevel 1 (
  echo [ERROR] Copy failed. Try Run as administrator.
  pause
  exit /b 1
)

if exist "%MODDIR%OverlayPaks\WS-WindowsNoEditor_2_P.sig" (
  copy /Y "%MODDIR%OverlayPaks\WS-WindowsNoEditor_2_P.sig" "!GAMEPAKS!\" >nul
)

echo [OK] Installation complete.
echo Restart Soulmask, Mods -^> Apply FreeBuild No Collision, then test.
echo.
pause
