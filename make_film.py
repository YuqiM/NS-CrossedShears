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
    n=min(n,int(n*(540 if x==910 else 1140)/max(1,face(k,n).getlength(s))));f=face(k,n);box=D.textbbox((x,y),s,font=f,anchor=a)
    assert min(box[0],box[1])>=0 and box[2]<1280 and box[3]<720,(s,box)
    D.text((x,y),s,font=f,anchor=a,fill=c)
def line(x,y,u,v,col=rail,w=2):D.line((x,y,u,v),fill=col,width=w)
def smooth(x):
    x=min(1,max(0,x));return x*x*(3-2*x)
title="When two shears meet"
code="JSP-000005"
credits="Initial mode calculation   •   Forced breakdown work by OpenAI"
screen=[["Two crossing shears","Initial velocity","u = (sin by, sin ax)","Period 2π in each coordinate"],["Follow the arrows","Horizontal flow","Depends on y","Vertical flow depends on x"],["Cross terms","Each pattern carries the other","u · ∇u","Products create mixed modes"],["Will the mixed mode survive?","Start with a = b = 1","k = (1, 1)","Look at the sum frequency"],["The same wavelength","Direction of transport","V = (1, 1)","Common factor 1/2 omitted"],["Full cancellation","Pressure removes","all of V","No mixed mode remains"],["The constraint","Incompressibility","div u = 0","It must still hold an instant later"],["A sideways change","At each frequency","k · ∂ₜ û = 0","Project off the parallel part"],["Halve one wavelength","Set a = 1 and b = 2","u₁ = sin(2y)","u₂ = sin(x)"],["A new direction","Wave vector","k = (1, 2)","One across and two up"],["Transport points elsewhere","Transport direction","V = (2, 1)","Two across and one up"],["What survives?","V − (4/5)k","(6/5, −3/5)","The velocity rate is −1/2 times this"],["Energy can still decrease","Mean kinetic energy per unit volume","K′(0) = −ν(a² + b²)/2","Mixed amplitudes start at zero"],["Only an initial derivative","Smooth planar data in three dimensions","No singularity here","The third component stays zero"],["The actual question","Alternatives C and D allow a smooth force","Whole space or periodic box","The unforced alternatives are different"],["A harder cancellation","OpenAI’s forced construction","A shrinking core and pulses","The force must extend smoothly"]]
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
    if i<4 or i==8:
        b=2 if i==8 else 1
        for j in range(10):
            for k in range(8):
                x=100+48*j;y=205+44*k
                dx=17*math.sin(2*math.pi*b*(7-k)/8);dy=-17*math.sin(2*math.pi*j/10)
                if i==1:
                    if s<3.5:dy=0
                    else:dx=0
                line(x-dx,y-dy,x+dx,y+dy,mint,2)
                dot(x+dx,y+dy,gold,3)
        side()
    elif i in (4,5,9,10,11):
        ox,oy=140,493
        for j in range(3):
            line(ox+118*j,192,ox+118*j,535);line(85,oy-118*j,575,oy-118*j)
        a,b=1,(2 if i>=9 else 1)
        def vec(x,y,c):
            xx=ox+118*x;yy=oy-118*y
            line(ox,oy,xx,yy,c,5);dot(xx,yy,c,8)
        vec(a,b,mint)
        if i!=9:vec(b,a,gold)
        if i in (5,11):
            g=2*a*b/(a*a+b*b)
            vec(b-v*a*g,a-v*b*g,coral)
        side()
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
