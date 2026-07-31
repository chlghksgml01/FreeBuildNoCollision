@echo off
setlocal EnableExtensions EnableDelayedExpansion
title FreeBuild No Collision - Uninstall
set "MODDIR=%~dp0"
for %%I in ("%MODDIR%..\..\Content\Paks") do set "GAMEPAKS=%%~fI"

echo ================================================
echo  FreeBuild No Collision - Uninstaller
echo ================================================
echo.

del /F /Q "!GAMEPAKS!\WS-WindowsNoEditor_2_P.pak" 2>nul
del /F /Q "!GAMEPAKS!\WS-WindowsNoEditor_2_P.sig" 2>nul

echo [OK] Removed overlay from:
echo   !GAMEPAKS!
echo.
pause
