@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo === MisaAutoFishing - building EXE ===
echo.
where python >nul 2>&1
if errorlevel 1 goto nopython
echo [1/2] Installing dependencies (mss, numpy, pyinstaller)...
python -m pip install --upgrade -r requirements.txt pyinstaller
if errorlevel 1 goto fail
echo.
echo [2/2] Building MisaAutoFishing.exe...
python -m PyInstaller --noconfirm --onefile --windowed --uac-admin --name MisaAutoFishing misa_auto_fishing.py
if errorlevel 1 goto fail
copy /y "dist\MisaAutoFishing.exe" "MisaAutoFishing.exe" >nul
rmdir /s /q build >nul 2>&1
rmdir /s /q dist >nul 2>&1
del /q MisaAutoFishing.spec >nul 2>&1
echo.
echo DONE! MisaAutoFishing.exe is in this folder.
pause
exit /b 0
:nopython
echo Python not found.
echo Install Python 3.10 or newer from https://www.python.org/downloads/
echo and tick "Add python.exe to PATH" during installation. Then run this file again.
pause
exit /b 1
:fail
echo.
echo Build failed - see the messages above.
pause
exit /b 1
