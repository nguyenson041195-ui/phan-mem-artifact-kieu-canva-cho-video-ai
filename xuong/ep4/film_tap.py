import film as F,film2 as G,math,sys,os,subprocess,cairocffi as C
from film import *
from film2 import heap
def house(c,x,y,s,cr=0,t=0):
    c.save();c.translate(x,y);c.scale(s,s);R(c,-200,-110,400,300,0,'#f3e6cf',INK,9)
    P(c,[(-240,-110),(0,-260),(240,-110)],'#d9342b',INK,10);R(c,-60,60,120,130,10,'#8a5a3a',INK,8)
    for k in(-140,80):R(c,k,-60,70,70,8,'#9fd3e8',INK,7)
    if cr>0:
        pts=[(30,-110),(10,-60),(40,-20),(5,30),(30,80),(0,130)];n=max(2,int(len(pts)*cr));L(c,pts[:n],INK,9)
    face(c,0,-10,.8,'scare' if cr>.3 else 'calm',t);c.restore()
def bar(c,x,y,w,t,marks=0,k=1):
    R(c,x,y-34,w,68,30,'#6f7b86',INK,8)
    for i in range(int(w/46)):L(c,[(x+20+i*46,y-30),(x+40+i*46,y+30)],'#4c5660',7)
    if marks:
        for j,(lab,f) in enumerate((('HÃNG',.22),('CB4',.5),('d12',.78))):
            if marks>j:
                u=back(cl((marks-j)/.5));xx=x+w*f;R(c,xx-62,y-24,124,48,10,'#c9d1d8',INK,5);T(c,lab,xx,y+14,34,INK)
def hand(c,x,y,s,op,mud=0):
    c.save();c.translate(x,y);c.scale(s,s);sk='#f2c29b'
    if op<.5:O(c,0,0,110,sk,INK,9);[L(c,[(-60+i*40,-60),(-60+i*40,20)],'#c98f68',6) for i in range(4)]
    else:
        R(c,-110,-60,220,200,60,sk,INK,9)
        for i in range(4):R(c,-100+i*55,-210,44,170,22,sk,INK,8)
        R(c,-190,-10,110,46,22,sk,INK,8)
        for i in range(int(14*mud)):O(c,-70+(i*53)%150,-20+(i*37)%130,12+i%3*4,'#6b4a2e',a=.9)
    c.restore()
def bars(c,s):
    y=-1000*(1-ease(s/.2))
    if s>0:
        for i in range(8):R(c,90+i*125,430+y,26,900,6,'#37323f',INK,5)
def scene4(c,id,t,p,amp,T0):
    if id=='hook':
        head(c,t+.3,'CÙNG TIỀN XÂY NHÀ','SAO NHÀ NỨT?')
        cr=ease((t-p[0][0]-1.6)/1.2);house(c,540,920+math.sin(t*20)*3*(cr>0)*(cr<1),1.5,cr,t)
        u=ease((t-p[1][0])/.5)
        if u>0:
            steel(c,180-300*(1-u),1180,.6,t,'sly');bag(c,900+300*(1-u),1160,.62,t,'sly',math.sin(t*5)*.05)
            heap(c,540,1420-90*u,150,120,'sly',t)
        u=ease((t-p[2][0]+.1)/.4);host(c,250-900*(1-u),1560,1.15,T0,amp) if u>0 else 0
    elif id=='thep':
        head(c,t,'NGHI PHẠM SỐ 1','THÉP');x=540-900*(1-ease(t/.5))
        steel(c,x,700,.95,t,'calm' if t<p[3][0] else 'scare');arms(c,x,760,190,t)
        if t>p[1][0]:
            u=ease((t-p[1][0])/.4);bar(c,90,1060,900*u+1,t,(t-p[2][0])*1.6 if t>p[2][0] else 0)
        if t>p[2][0]:T(c,'Chữ dập nổi khi cán',540,980,40,'#ffffff',o=INK,ow=10)
        if t>p[3][0]-.2:
            u=ease((t-p[3][0]+.2)/.4);x2=90-1000*(1-u);R(c,x2,1200-30,900,60,30,'#8a949d',INK,8);T(c,'?',x2+450,1218,60,'#ffe14a',o=INK,ow=12)
        stamp(c,t-p[3][0]-.1,540,1200,'ĐÁNG NGHI','#c8302f',110)
        src(c,'Ghi nhãn trên thanh: TCVN 1651-2:2018 (Sở KH&CN Hải Phòng)',1352)
    elif id=='ximang':
        head(c,t,'NGHI PHẠM SỐ 2','XI MĂNG');x=310-700*(1-ease(t/.5))
        bag(c,x,860,1.05,t,'sly' if t<p[3][0] else 'scare',math.sin(t*3)*.04)
        if t>p[1][0]:
            k=back((t-p[1][0])/.3);c.save();c.translate(780,640);c.scale(k,k);R(c,-200,-90,400,170,18,'#fff8e6',INK,8);T(c,'NGÀY SX',0,-30,40,INK);T(c,'15/12/2026',0,40,52,'#c8302f');c.restore()
            T(c,'Ngày minh họa',780,775,26,'#ffffff',b=False,o=INK,ow=6)
        if t>p[2][0]:
            u=ease((t-p[2][0]-.4)/2.6);n=int(round(60*u));R(c,600,830,360,380,30,'#ffffff',INK,10);R(c,600,830,360,90,30,'#c8302f',INK,10);R(c,606,880,348,40,0,'#c8302f');T(c,'BẢO HÀNH',780,895,40)
            T(c,str(n),780,1090,150,INK);T(c,'ngày',780,1170,40,'#4a4f57',b=False)
        if t>p[3][0]:
            for i,(dx,dy,r) in enumerate(((-90,1100,40),(60,1110,50),(140,1050,32),(-20,1030,40))):
                s=ease((t-p[3][0]-i*.15)/.3);P(c,[(x+dx-r*s,dy),(x+dx,dy-r*s),(x+dx+r*s,dy+r*.2*s),(x+dx+r*.3*s,dy+r*s)],'#9a95a0',INK,5) if s>0 else 0
        stamp(c,t-p[3][0],420,700,'TẠM GIỮ','#b0471a',120);src(c,'TCVN 6260:2020, xi măng poóc lăng hỗn hợp',1352)
    elif id=='cat':
        head(c,t,'NGHI PHẠM SỐ 3','CÁT');u=ease(t/.5)
        heap(c,300-600*(1-u),1250,230,260,'sly' if t<p[2][0] else 'scare',t)
        if p[1][0]<t<p[3][0]:
            op=cl((t-p[1][0]-1.1)/.3);hand(c,780,900,1.25,op,cl((t-p[2][0])/.6))
            if t>p[2][0]:stamp(c,t-p[2][0]-.3,780,1180,'CÁT BẨN','#7a4a1e',90)
        if t>p[3][0]:
            k=back((t-p[3][0])/.3);c.save();c.translate(740,860);c.scale(k,k);R(c,-260,-230,520,460,40,'#ffffff',INK,10)
            T(c,'Bùn, bụi, sét',0,-140,44,INK);T(c,'≤ 3%',0,40,170,'#c8302f');T(c,'bê tông B30 trở xuống',0,150,36,'#4a4f57',b=False);c.restore()
        bars(c,t-p[4][0]);stamp(c,t-p[4][0]-.15,540,900,'BẮT!','#c8302f',170)
        src(c,'TCVN 7570:2006, Bảng 2. Nguồn: Tạp chí KHCN Xây dựng (IBST), 2019',1352)
    elif id=='meo':
        T(c,'TRƯỚC KHI XUỐNG TIỀN',540,200,60,o=INK,ow=16);T(c,'NHỚ 3 VIỆC',540,320,112,'#ffe14a',o=INK,ow=22)
        it=[('Giấy hợp quy','Kèm phiếu xuất xưởng'),('Xem tận mắt','Đừng chỉ nghe báo giá'),('Nghi thì thí nghiệm','Trước khi đổ bê tông')]
        for i,(a,b) in enumerate(it):
            u=ease((t-p[i+1][0]+.1)/.3);y=590+i*250
            R(c,120,y-70,130,130,26,'#ffffff',INK,9)
            if u>0:
                T(c,a,290+60*(1-u),y,56,INK,'l',a=u);T(c,b,290+60*(1-u),y+60,42,'#6a5a66','l',False,a=u)
                q=cl((t-p[i+1][0]-.5)/.25)
                if q>0:
                    m=[(145,y-5),(180,y+35),(238,y-75)]
                    if q<.4:L(c,[m[0],(m[0][0]+35*q/.4,m[0][1]+40*q/.4)],'#1f8f4e',24)
                    else:r=(q-.4)/.6;L(c,[m[0],m[1],(m[1][0]+58*r,m[1][1]-110*r)],'#1f8f4e',24)
            if i<2:L(c,[(130,y+122),(930,y+122)],'#e2d3b4',5)
        host(c,540,1760,.72,T0,amp,False)
    if id in('thep','ximang','cat'):host(c,540,1790,.66,T0,amp,False)
    if id=='cta':
        T(c,'KHAI BÁO ĐI!',540,250,118,'#ffe14a',o=INK,ow=24);k=back(t/.35);c.save();c.translate(540,560);c.scale(k,k)
        R(c,-470,-220,940,420,60,'#ffffff',INK,11);P(c,[(-40,192),(60,192),(-20,290)],'#ffffff',INK,11);R(c,-60,160,150,36,0,'#ffffff')
        for i,nm in enumerate(('Thép','Xi măng','Cát')):
            x=-300+i*300;y=-40-abs(math.sin(t*5+i))*18
            if i==0:steel(c,x,y,.36,t,'calm')
            elif i==1:bag(c,x,y,.5,t,'sly')
            else:
                c.new_path();c.move_to(x-95,y+85);c.curve_to(x-50,y-20,x-25,y-80,x,y-82);c.curve_to(x+25,y-80,x+50,y-20,x+95,y+85);c.close_path();fs(c,'#f2c14e',INK,7);face(c,x,y+20,.65,'scare',t)
            T(c,nm,x,150,44,INK)
        c.restore();host(c,540,1150,1.25,T0,amp)
        T(c,'Giọng đọc AI. Công trình cụ thể, hỏi kỹ sư giám sát.',540,1640,30,b=False,o=INK,ow=7)
F.scene=scene4
if __name__=='__main__':
    if sys.argv[1]=='s':
        for x in sys.argv[2:]:
            s=C.ImageSurface(C.FORMAT_RGB24,W,H);F.frame(C.Context(s),int(float(x)*30));s.write_to_png(f'f{x}.png')
    else:
        a,b,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
        e=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgra -s {W}x{H} -r 30 -i - -c:v libx264 -crf 19 -preset veryfast -pix_fmt yuv420p -threads 1 {o}.tmp.mp4',shell=True,stdin=subprocess.PIPE)
        s=C.ImageSurface(C.FORMAT_RGB24,W,H)
        for f in range(a,b):F.frame(C.Context(s),f);s.flush();e.stdin.write(bytes(s.get_data()))
        e.stdin.close()
        if e.wait()==0:os.rename(o+'.tmp.mp4',o+'.mp4')
