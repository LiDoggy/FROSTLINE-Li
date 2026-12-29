@echo off
setlocal
cd /d "%~dp0"

where python >nul 2>nul
if not errorlevel 1 (
  python "%~dp0one_click_prepare.py"
  goto :end
)

where py >nul 2>nul
if not errorlevel 1 (
  py -3 "%~dp0one_click_prepare.py"
  goto :end
)

echo [ERROR] Python 3 not found.
echo Please install Python 3 from https://www.python.org/ and check 'Add python.exe to PATH'.

:end
pause
