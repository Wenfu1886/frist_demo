@echo off
echo Checking port 8080...
netstat -ano | findstr :8080
echo.
echo Finding process details...
for /f "tokens=5" %%a in ('netstat -ano ^| findstr :8080 ^| findstr LISTENING') do (
    echo Process PID: %%a
    tasklist /FI "PID eq %%a"
)