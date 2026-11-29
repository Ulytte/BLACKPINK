# 원래 배선 그림 위에 "고쳐야 할 곳"만 형광으로 표시
import json, pathlib, html
exec(open(pathlib.Path(__file__).with_name('render_exp.py'),encoding='utf8').read().split("HERE=pathlib.Path")[0])
HERE=pathlib.Path(__file__).parent
d=json.loads((HERE/'wiring-EXP.json').read_text(encoding='utf8')); H=d['holes']
sv=board(d)
J={tuple(j[1:3]):i+1 for i,j in enumerate(d['board_jumpers'])}
fix=[
 ('1','LM358 전원 경로 (이번에 끊겼던 곳)',[('T+50','B+50'),('B+25','B+26'),('i10','B+8')],
  '보드 기준: T+1→B+1, B+25↔B+26, i54→B+43 (빨간 + 레일끼리). 탐침 h54 ≈ 5 V면 OK'),
 ('2','D3 PWM → 필터 입구 점퍼',[('j52','i52'),('i52','a17')],'보드 기준: Arduino ~3 → j12, 점퍼 i12 → a47 (47행 a~e 쪽). 탐침 c47 최소 0 / 최대 5 V'),
 ('3','CS = 104 세 개 병렬 (전해 10 µF 대신)',[('c30','c32'),('d30','b32'),('e30','e32')],'보드 기준: c34–c32, d34–b32, e34–e32 (방향 없음). 최소 2개'),
 ('4','CV = 104 한 개 (전해 10 µF 대신)',[('c40','T-32')],'보드 기준: c24 – a 쪽 파란 − 레일 (24행 옆)'),
]
ov=[]
import re as _re
def mir(h):   # 도면 구멍 → 팀 보드(반대쪽 끝부터 센 번호): 행 64−n, 레일 51−n
    m=_re.fullmatch(r'([a-j])(\d+)',h)
    if m: return f'{m.group(1)}{64-int(m.group(2))}'
    m=_re.fullmatch(r'([TB][+-])(\d+)',h); return f'{m.group(1)}{51-int(m.group(2))}'
for no,title,segs,desc in fix:
    xs=[];ys=[]
    for a,b in segs:
        (x1,y1),(x2,y2)=pos(a),pos(b); xs+= [x1,x2]; ys+=[y1,y2]
        ov.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#ffe600" stroke-width="22" stroke-linecap="round" opacity=".55"/>')
        for (x,y),h in (((x1,y1),a),((x2,y2),b)):
            ov.append(f'<circle cx="{x}" cy="{y}" r="13" fill="none" stroke="#e60000" stroke-width="4"/>')
            if no!='3' and h not in ('B+25','B+26'):
                ov.append(f'<rect x="{x-38}" y="{y+14}" width="76" height="22" rx="4" fill="#e60000"/><text x="{x}" y="{y+31}" font-size="15" font-weight="700" fill="#fff" text-anchor="middle">보드 {mir(h)}</text>')
    if no=='1':
        (ax,ay)=pos('B+25'); ov.append(f'<rect x="{ax-70}" y="{ay+14}" width="170" height="22" rx="4" fill="#e60000"/><text x="{ax+15}" y="{ay+31}" font-size="15" font-weight="700" fill="#fff" text-anchor="middle">보드 B+25 ↔ B+26</text>')
    if no=='3':
        bx=min(xs)-10; by=max(ys)+24
        ov.append(f'<rect x="{bx-150}" y="{by}" width="300" height="24" rx="4" fill="#e60000"/><text x="{bx}" y="{by+18}" font-size="15" font-weight="700" fill="#fff" text-anchor="middle">보드 c34–c32 · d34–b32 · e34–e32</text>')
    i0=xs.index(min(xs)) if no in ('2','3') else 0
    cx,cy=xs[i0]-30,ys[i0]-28
    ov.append(f'<circle cx="{cx}" cy="{cy}" r="17" fill="#e60000"/><text x="{cx}" y="{cy+7}" font-size="21" font-weight="700" fill="#fff" text-anchor="middle">{no}</text>')
# 구리 회로(1~9행) 회색 처리 = 안 꽂아도 됨
(x0,_),(x1,_)=pos('a2'),pos('a8'); (_,yt),(_,yb)=pos('a1'),pos('j1')
ov.append(f'<rect x="{x0-16}" y="{yt-16}" width="{x1-x0+32}" height="{yb-yt+32}" rx="8" fill="#9aa0a6" opacity=".72"/>')
ov.append(f'<line x1="{x0-16}" y1="{yt-16}" x2="{x1+16}" y2="{yb+16}" stroke="#555" stroke-width="5"/><line x1="{x1+16}" y1="{yt-16}" x2="{x0-16}" y2="{yb+16}" stroke="#555" stroke-width="5"/>')
ov.append(f'<rect x="{(x0+x1)/2-100}" y="{(yt+yb)/2-22}" width="200" height="44" rx="6" fill="#333"/><text x="{(x0+x1)/2}" y="{(yt+yb)/2+8}" font-size="20" font-weight="700" fill="#fff" text-anchor="middle">구리 회로: 안 꽂음</text>')
# 범례
lg=['<rect x="150" y="900" width="1560" height="235" rx="10" fill="#fff8c4" stroke="#e6c200" stroke-width="2"/>','<text x="172" y="1124" font-size="18" font-weight="700" fill="#e60000">회색 X = 구리 회로(74HC14·RF·CD2·점퍼 23~28·D5·D6·구리 집게) 안 꽂아도 됨. 위 레일의 5V·GND·온도센서·LCD 선은 꼭 꽂기</text>','<text x="172" y="1098" font-size="18" font-weight="700" fill="#e60000">빨간 꼬리표 = 네 보드에 인쇄된 번호 (도면 숫자 n → 보드 64−n, 레일 51−n). LM358 1번 핀 줄에 54가 적혀 있으면 맞는 것</text>']
for i,(no,title,_,desc) in enumerate(fix):
    y=935+i*44
    lg.append(f'<circle cx="182" cy="{y-7}" r="15" fill="#e60000"/><text x="182" y="{y}" font-size="18" font-weight="700" fill="#fff" text-anchor="middle">{no}</text>')
    lg.append(f'<text x="210" y="{y}" font-size="20" font-weight="700" fill="#222">{html.escape(title)}</text>')
    lg.append(f'<text x="700" y="{y}" font-size="18" fill="#333">{html.escape(desc)}</text>')
sv=sv.replace('height="910"','height="1150"').replace('viewBox="0 0 1722 910"','viewBox="0 0 1722 1120"')
import re
sv=re.sub(r'viewBox="0 0 (\d+) 910"',r'viewBox="0 0 \1 1150"',sv)
sv=sv.replace('</svg>','\n'.join(ov+lg)+'\n</svg>')
(HERE/'breadboard-EXP-수정표시.svg').write_text(sv,encoding='utf8'); print('ok')
