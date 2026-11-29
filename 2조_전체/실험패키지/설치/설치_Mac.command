#!/bin/bash
# 2조 실험 프로그램 설치 (macOS). 더블클릭으로 실행 (안 되면 터미널에서: bash 설치_Mac.command)
set -e
echo "=== 2조 실험 프로그램 설치 (macOS) ==="
if ! command -v brew >/dev/null 2>&1; then
  echo "[0/3] Homebrew 설치 (암호를 물어보면 Mac 로그인 암호 입력)"
  /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
  eval "$(/opt/homebrew/bin/brew shellenv 2>/dev/null || /usr/local/bin/brew shellenv)"
fi
echo "[1/3] Arduino IDE 설치"; brew install --cask arduino-ide || true
echo "[2/3] Python 3 설치";    brew install python || true
echo "[3/3] Python 패키지 설치"
python3 -m pip install --user pyserial numpy matplotlib || python3 -m pip install --break-system-packages pyserial numpy matplotlib
python3 -c "import serial, numpy, matplotlib; print('Python 패키지 OK')"
echo "끝. Arduino IDE는 응용 프로그램 폴더에서 실행하세요."
