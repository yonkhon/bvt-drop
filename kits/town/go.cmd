@echo off
rem ZERO REELS: draws every picture on the graphics card, then makes the video parts.  Start again any time, finished pictures are kept.
cd /d "%~dp0"
set BL=%~1
set GPU=1
set W=1080
set SP=%~2
if "%SP%"=="" set SP=64
set OUT=%~dp0frames
for /L %%i in (1,1,6) do "%BL%" -b --factory-startup -P render.py -- film 0 3153 >> log.txt 2>&1
for %%a in (0 800 1600 2400) do call :part %%a
echo ALLDONE >> log.txt
exit /b
:part
set N=800
if %1==2400 set N=753
"%BL%" -b --factory-startup -P encode.py -- frames %1 %N% part%1.mp4 >> log.txt 2>&1
exit /b
