# 검증기 자체 시험: 일부러 배선을 틀리게 바꿨을 때 validate_half.py가 잡아내는지
import json, subprocess, pathlib, copy, shutil
src=pathlib.Path('wiring-HALF.json'); orig=src.read_text(encoding='utf8')
def mut(desc, fn):
    d=json.loads(orig); fn(d); src.write_text(json.dumps(d,ensure_ascii=False),encoding='utf8')
    r=subprocess.run(['python3','validate_half.py'],capture_output=True,text=True)
    caught=r.returncode!=0; print(('잡음  ' if caught else '놓침! ')+desc); return caught
ok=True
try:
    ok&=mut('CD를 RPB1 자리(h9)에 꽂음(구멍 중복)', lambda d: d['holes'].__setitem__('CD.1','h9'))
    ok&=mut('R1 두 다리를 같은 줄(c16, d16)에 꽂음', lambda d: d['holes'].__setitem__('R1.2','d16'))
    ok&=mut('5V 점퍼 j8→B+8 빠짐 (이번에 실제로 겪은 문제)', lambda d: d['board_jumpers'].remove(['5V','j8','B+8','P']))
    ok&=mut('SINE 점퍼 c9→c14 빠짐', lambda d: d['board_jumpers'].remove(['SINE','c9','c14','I']))
    ok&=mut('D3 선을 a2 대신 f2에 꽂음 (반대편)', lambda d: (d['holes'].__setitem__('UNO.D3','f2'), d['external_leads'].__setitem__([e for e,_ in d['external_leads']].index('UNO.D3'),['UNO.D3','f2'])))
    ok&=mut('C2를 + 레일에 꽂음', lambda d: d['holes'].__setitem__('C2.2','T+10'))
finally:
    src.write_text(orig,encoding='utf8')
print('전부 잡아냄' if ok else '놓친 것 있음'); raise SystemExit(0 if ok else 1)
