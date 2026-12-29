@echo off
setlocal
set "IVANTI=C:\Program Files (x86)\Ivanti\Workspace Control\pwrgate.exe"
set "EMOLPAT_TEST_HELPER=%~dp0emolpat_test_launcher.py"
if not exist "%IVANTI%" exit /b 1
if not exist "%EMOLPAT_TEST_HELPER%" exit /b 1
powershell.exe -NoProfile -Command "$p=ConvertTo-Json -Compress -InputObject $env:EMOLPAT_TEST_HELPER; Set-Clipboard -Value ('import runpy; print(runpy.run_path(' + $p + ')[''main''](''install''))')"
if errorlevel 1 exit /b 1
start "" "%IVANTI%" 15694
echo Python FELLES: Ctrl+V, Enter. TEST only.
pause
