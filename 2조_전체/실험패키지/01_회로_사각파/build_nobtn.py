# 버튼 없는 사각파 보드 (Rev 7b) — Rev 7 생성기에서 버튼 관련 줄만 빼서 다시 만듦
# 출력: wiring-SQ-nobtn.json, validation-SQ-nobtn.json, breadboard-SQ-nobtn.svg, schematic-SQ-nobtn.svg
import pathlib, re
HERE=pathlib.Path(__file__).parent
def run(name, subs, drop=()):
    s=(HERE/name).read_text(encoding='utf8')
    s='\n'.join(l for l in s.split('\n') if not any(k in l for k in drop))
    for a,b in subs:
        assert a in s, (name,a); s=s.replace(a,b)
    try: exec(compile(s,name,'exec'),{'__file__':str(HERE/name)})
    except SystemExit as e:
        if e.code: raise
run('wiring_sq.py',[("'configuration':'SQ-Rev7'","'configuration':'SQ-Rev7b'"),("'wiring-SQ.json'","'wiring-SQ-nobtn.json'")],
    drop=("part('SW'","ext('UNO.D7'","net('BTN'","net('GND'"))
run('validate_sq.py',[("'wiring-SQ.json'","'wiring-SQ-nobtn.json'"),("'validation-SQ.json'","'validation-SQ-nobtn.json'")])
run('render_sq.py',[("'wiring-SQ.json'","'wiring-SQ-nobtn.json'"),("'breadboard-SQ.svg'","'breadboard-SQ-nobtn.svg'"),
    ("('#222','GND'),('#1f6fb2','측정(A2·A3)·버튼')","('#1f6fb2','측정(A2·A3)')"),(" · 검은 사각 = 버튼(대각선 두 다리만 사용)","")])
run('schematic_sq.py',[("'schematic-SQ.svg'","'schematic-SQ-nobtn.svg'"),("('D7','버튼 입력',520),",""),
    ("사각파 전용 (Rev 7)","사각파 전용 (Rev 7b, 버튼 없음)"),("와셔 전극 2개, 버튼, LCD","와셔 전극 2개, LCD · PC에서 q 입력 시 측정")],
    drop=("L((340,520),(470,520)","L((470,505),(530,495))","L((535,520),(580,520)","짧게: 측정 · 1.5초"))
