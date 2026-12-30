"""Render from this directory with Pillow and ffmpeg. Pass a text file listing
two 56 s narration WAVs, one per line. Omit it for a silent captioned cut."""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
from functools import lru_cache
import subprocess as sp,sys,os,math
rows=Path('narration.txt').read_text().splitlines()
assert len(rows)==16
path=Path(os.getenv('FONT_ROOT','/usr/share/fonts/truetype/artifacts'))
@lru_cache(None)
def face(k,n):
    return ImageFont.truetype(str({'b':path/'dm-sans/DMSans_700Bold.ttf','t':path/'fraunces/Fraunces_400Regular.ttf','m':'/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf','r':path/'dm-sans/DMSans_400Regular.ttf'}[k]),n)
bg='#101a33';ice='#e9f3ff'; mint='#77e3c6'; gold='#ffd271'; coral='#ff9584'; mist='#aac0dc'; rail='#344468'
def txt(x,y,s,n=32,c=ice,k='m',a='mm'):
    f=face(k,n);box=D.textbbox((x,y),s,font=f,anchor=a)
    assert min(box[0],box[1])>=0 and box[2]<1280 and box[3]<720,(s,box)
    D.text((x,y),s,font=f,anchor=a,fill=c)
def line(x,y,u,v,col=rail,w=2):D.line((x,y,u,v),fill=col,width=w)
def smooth(x):
    x=min(1,max(0,x));return x*x*(3-2*x)
title="Two products on credit"
code="JSP-001033"
credits="Interpolation after Bini et al.  •  See the essay for proof credits"
screen=[["Two products on credit","Multiply two lines","a + bt     ×     c + dt","Keep just the first two coefficients"],["The term we can drop","The exact product has three coefficients","ac + (ad + bc)t + bd t²","Our output is the pair (ac, ad + bc)"],["A direct calculation","Three products of input forms","ac      ad      bc","Count product gates separately from linear work"],["Use two readings","Example  f(t) = (1+t)²","f(0) = 1","f(1) = 4"],["A secant slope","Change in f per unit t","[ f(t) − f(0) ] / t","At t = 1 the slope is 3"],["One unwanted term","Target slope 2","2 + t","The error is exactly t"],["Move toward zero","An exact algorithm must stop","t ≠ 0","Shrinking t leaves a nonzero error"],["Cancel the error","Slopes at −1 and 1","(1 + 3) / 2 = 2","The linear errors cancel"],["No saving yet","Share the reading at zero","f(−1),   f(0),   f(1)","Three product gates again"],["One shared parameter","Four factors, one t","B(t) ⊗ B(t) ⊗ B(t) ⊗ B(t)","Independent input coordinates after grouping"],["Degrees add","Select either B or tE from each factor","0 ≤ degree ≤ 4","The constant term selects B every time"],["Five settings","Evaluate at t = 1, 2, 3, 4, 5","5,  −10,  10,  −5,  1","Interpolate back to zero"],["The first crossover","Four copies","80 versus 81","A saving of one product gate"],["Beyond four","Cost at k copies","(k+1) 2ᵏ","The extra factor has kth root tending to one"],["The matrix question","Cost counts all arithmetic, including linear work","M(n) = O(nᵗ)","The exponent is the infimum of admissible powers"],["Your experiment","Try the tensor lab","5 × 16 = 80","Compare exact counts with total running time in mind"]]
def frame(t):
    global D
    im=Image.new('RGB',(1280,720),bg);D=ImageDraw.Draw(im)
    i=int(t//7);s=t%7;v=smooth(s/6)
    if i>=16:
        txt(640,185,title,50,ice,'t')
        txt(640,286,'Yuqi Meng    /    '+code+'    /    Exposition v1.0.0',30,mint,'b')
        txt(640,389,credits,25)
        txt(640,440,'ChatGPT generated the lesson and code. Synthetic narration.',26,mist)
        txt(640,527,'Essay.pdf     •     Lab.html     •     Lesson.lean',28,gold)
        return im
    txt(63,46,code+'    /    '+title.upper(),20,mint,'b','lm')
    txt(1215,46,f'{i+1:02}  /  16',20,mist,'b','rm')
    txt(63,109,screen[i][0],47,ice,'t','lm')
    line(63,156,1217,156)
    def dot(x,y,c,r=7):D.ellipse((x-r,y-r,x+r,y+r),fill=c)
    def card():
        a,b,c=screen[i][1:]
        txt(640,238,a,32,mist);txt(640,353,b,43,gold);txt(640,475,c,28,mint,'b')
    def side():
        a,b,c=screen[i][1:]
        txt(910,254,a,29,mist);txt(910,358,b,35,gold);txt(910,467,c,25,mint,'b')
    if i in (3,4,5,6,7):
        X=lambda u:345+201*u
        Y=lambda y:520-74*y
        line(85,520,593,520);line(345,180,345,550)
        D.line([(X(u/100),Y((1+u/100)**2)) for u in range(-108,109)],fill=mint,width=4)
        for u in ([-1,1] if i==7 else [1-.92*v if i==6 else 1]):
            line(X(-1),Y(1-(2+u)),X(1),Y(1+2+u),gold,3) if u==-1 else line(X(-.35),Y(1-.35*(2+u)),X(1),Y(1+2+u),gold,3)
            dot(X(u),Y((1+u)**2),gold)
        dot(X(0),Y(1),ice);txt(250,212,'f(t) = (1+t)²',24,mint)
        txt(548,551,'1',22);txt(142,551,'−1',22);side()
    elif i in (11,12,13):
        for j in range(5):
            for k in range(16):
                x=110+30*k;y=237+j*63
                dot(x,y,mint if 16*j+k<80*v else rail,9)
        txt(333,552,'5 settings × 16 gates',23,mint);side()
    else:card()
    line(63,595,1217,595);line(63,595,63+1154*t/112,595,mint,3)
    lines=['']
    for word in rows[i].split():
        if face('r',28).getlength(lines[-1]+' '+word)>1146: lines.append('')
        lines[-1]=(lines[-1]+' '+word).strip()
    assert len(lines)<=2,lines
    for j,z in enumerate(lines):txt(640,654-(len(lines)-1)*18+j*37,z,28,ice,'r')
    return im
def stamp(n):return '00:%02d:%02d.000'%(n//60,n%60)
Path('Film.en.vtt').write_text('WEBVTT\n\n'+''.join(stamp(7*i)+' --> '+stamp(7*i+7)+'\n'+s+'\n\n' for i,s in enumerate(rows)))
for i in range(17):frame(i*7+4)
args=['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','12','-i','-']
if len(sys.argv)>1:
    for f in Path(sys.argv[1]).read_text().splitlines():args+=['-i',f]
    args+=['-filter_complex','[1:a][2:a]concat=n=2:v=0:a=1,apad=whole_dur=119[a]','-map','0:v','-map','[a]','-c:a','aac','-b:a','96k','-ac','1']
p=sp.Popen(args+['-threads','4','-c:v','libx264','-pix_fmt','yuv420p','-crf','19','-movflags','+faststart','-t','119','Film.mp4'],stdin=sp.PIPE)
for i in range(119*12):p.stdin.write(frame(i/12).tobytes())
p.stdin.close()
if p.wait():raise SystemExit(1)
