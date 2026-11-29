@echo off
chcp 65001 >nul
echo === 2조 실험 프로그램 설치 (Windows 10/11) ===
echo Arduino IDE, Python 3, Python 패키지를 설치합니다. 창을 닫지 말고 기다려 주세요.
echo.
where winget >nul 2>nul
if errorlevel 1 (
  echo [오류] winget이 없습니다. Microsoft Store에서 "앱 설치 관리자"를 업데이트한 뒤 다시 실행하세요.
  pause & exit /b 1
)
echo [1/3] Arduino IDE 설치
winget install -e --id ArduinoSA.IDE.stable --accept-package-agreements --accept-source-agreements
echo [2/3] Python 3 설치
winget install -e --id Python.Python.3.12 --accept-package-agreements --accept-source-agreements
echo [3/3] Python 패키지 설치
set "PY=%LOCALAPPDATA%\Programs\Python\Python312\python.exe"
if not exist "%PY%" set "PY=py"
"%PY%" -m pip install --upgrade pip
"%PY%" -m pip install pyserial numpy matplotlib
echo.
echo === 확인 ===
"%PY%" -c "import serial, numpy, matplotlib; print('Python 패키지 OK')"
echo.
echo 끝. Arduino IDE는 시작 메뉴에서 실행하세요.
echo USB를 꽂아도 IDE에 포트가 안 보이면 CH340 드라이버를 설치해야 합니다 (보드 USB 칩 확인).
pause
