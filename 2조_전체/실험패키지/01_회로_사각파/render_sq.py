# Rev 6 배선 그림 — 팀 보드 방향 그대로 (a줄이 위일 때 1행이 오른쪽). 구멍 이름 = 보드에 인쇄된 번호
import json, re, html, math, pathlib
HERE=pathlib.Path(__file__).parent
src=(HERE/'../01_회로/render_exp.py').read_text(encoding='utf8')
body=src[:src.index("HERE=pathlib.Path")]
# 숫자 라벨을 거울 위치 기준으로: 화면 위치 r → 인쇄 번호 64−r
body=body.replace("x=X0+(r-1)*P; s.append(t(x,256,str(r),11,'#777')); s.append(t(x,548,str(r),11,'#777'))",
                  "x=X0+(r-1)*P; s.append(t(x,256,str(64-r),11,'#777')); s.append(t(x,548,str(64-r),11,'#777'))")
body=body.replace("for r in (1,5,10,15,20,25,30,35,40,45,50,55,60,63):","for r in (1,4,9,14,19,24,29,34,39,44,49,54,59,63):")
# 칩 홈: 1번 핀 쪽에 그리기
body=body.replace("""          s.append(f'<path d="M{x0} {(YROW["e"]+YROW["f"])/2-9} A9 9 0 0 1 {x0} {(YROW["e"]+YROW["f"])/2+9}" fill="#f4f1e8"/>')""",
"""          p1x=pos(dict(u)[1])[0]; nx=x0 if p1x<(x0+x1)/2 else x1
          s.append(f'<path d="M{nx} {(YROW["e"]+YROW["f"])/2-9} A9 9 0 0 {1 if nx==x0 else 0} {nx} {(YROW["e"]+YROW["f"])/2+9}" fill="#f4f1e8"/>')""")
body=body.replace("if UP=='U1.': s.append(t(x1+10,(YROW['e']+YROW['f'])/2+6,nm,15,'#111','start',True))","if UP=='U1.': s.append(t(x0-10,(YROW['e']+YROW['f'])/2+6,nm,15,'#111','end',True)); s.append(t(x1+12,(YROW['e']+YROW['f'])/2+6,'▶ 칩 홈(1번 핀 쪽)',13,'#c0392b','start',True))")
body=body.replace("xs=X0+(railrow(25)-1)*P+ P*1; s.append(t(xs,190,'레일 25/26 사이 끊김',11,'#999'))","xs=X0+(railrow(25)-1)*P+ P*1; s.append(t(xs,190,'레일 가운데 끊김 (이 회로는 오른쪽 절반만 씀)',11,'#999'))")
body=body.replace("        s.append(t(X0-18,YROW[c]+4,c,13,'#777','end'))","        s.append(t(X0-18,YROW[c]+4,c,13,'#777','end')); s.append(t(X0+62*P+12,YROW[c]+5,c,15,'#333','start',True))  # 줄 글자")
body=body.replace("items=[('#d62728','5 V'),('#222','GND'),('#d4a017','온도 DATA'),('#1f6fb2','측정·I2C'),('#e67e22','구동·전극'),('#2e8b57','주파수')]",
 "items=[('#222','GND'),('#1f6fb2','측정(A2·A3)·버튼'),('#e67e22','구동(D9·D8)·전극')]")
body=body.replace("'실선 = 브레드보드 점퍼 (원 안 숫자 = 점퍼 표 번호) · 점선 = 바깥 장치로 가는 선 · 베이지 막대 = 저항, 노랑 = 세라믹 C, 파랑 = 전해 C'",
 "'점선 = Arduino·와셔 집게로 가는 선 · 베이지 막대 = RQ 330 Ω · 검은 사각 = 버튼(대각선 두 다리만 사용) · LCD는 Arduino에 직접(5V·GND·A4·A5)'")
body=body.replace("xs=X0+(railrow(25)-1)*P+ P*1; s.append(t(xs,190,'레일 가운데 끊김 (이 회로는 오른쪽 절반만 씀)',11,'#999'))","")
body=body.replace("i*150","i*330")
body=body.replace("lx=X0; ly=860","lx=X0+(64-45-1)*P-100; ly=860")
body=body.replace("s.append(t(lx,ly+26,","s.append(t(lx,ly+26,")
exec(body)
d=json.loads((HERE/'wiring-SQ.json').read_text(encoding='utf8'))
def mir(h):
    m=re.fullmatch(r'([a-j])(\d+)',h)
    if m: return f'{m.group(1)}{64-int(m.group(2))}'
    m=re.fullmatch(r'([TB][+-])(\d+)',h); return f'{m.group(1)}{51-int(m.group(2))}'
dm=json.loads(json.dumps(d)); dm['holes']={k:mir(v) for k,v in d['holes'].items()}
dm['board_jumpers']=[[n,mir(a),mir(b),c] for n,a,b,c in d['board_jumpers']]
sv=board(dm)
lab=''.join(f'<rect x="{xx-10}" y="{YROW[c]-12}" width="20" height="22" rx="4" fill="#fff" stroke="#c9c2ad"/>'+t(xx,YROW[c]+5,c,15,'#333','middle',True)
            for c in 'abcdefghij' for xx in (X0+(64-46-1)*P+P/2, X0+(64-26-1)*P+P/2))
sv=sv.replace('</svg>',lab+'</svg>')
sv=sv.replace('<rect width="100%" height="100%" fill="#ffffff"/>','<rect width="100%" height="100%" fill="#ffffff"/>',1)
# CROP: 쓰는 영역(보드 1~26행)만 확대
xL=X0+(64-45-1)*P-120; xR=X0+(64-26-1)*P+260
sv=re.sub(r'<svg xmlns="http://www.w3.org/2000/svg" viewBox="[^"]*" width="\d+" height="\d+"',
          f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{xL} 0 {xR-xL} 910" width="{int((xR-xL)*2)}" height="1820"',sv,count=1)
sv=sv.replace('<rect width="100%" height="100%" fill="#ffffff"/>',f'<rect x="{xL}" y="0" width="{xR-xL}" height="910" fill="#ffffff"/>',1)
(HERE/'breadboard-SQ.svg').write_text(sv,encoding='utf8'); print('ok')
