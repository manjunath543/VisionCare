@echo off
cd /d "%~dp0"
set JAVA_HOME=D:\downlooads\jdk-17\jdk-17.0.20.1+1
set GRADLE_USER_HOME=D:\downlooads\.gradle
set PATH=D:\downlooads\flutter_sdk\flutter\bin;%JAVA_HOME%\bin;%PATH%

echo ========================================================
echo Starting VisionCare Mobile App...
echo ========================================================
flutter run
pause
