import film as F,math,sys,os,subprocess,cairocffi as C,random
from film import *
def grad(c,a,b):
    g=C.LinearGradient(0,0,0,H);g.add_color_stop_rgba(0,*rgb(a));g.add_color_stop_rgba(.75,*rgb(b));c.set_source(g);c.paint()
def yard(c):
    grad(c,'#123f5c','#3f95a8');O(c,200,470,80,'#fff3c4')
    for x,w,h in((-40,260,330),(250,180,460),(760,200,400),(930,220,540)):R(c,x,1330-h,w,h,0,'#1c5670')
    for x in range(0,W,120):R(c,x,1180,110,170,0,'#e07b39',INK,5);[L(c,[(x+20+k*22,1195),(x+20+k*22,1335)],'#b95a22',5) for k in range(4)]
    R(c,0,1340,W,600,0,'#4a3b35');R(c,0,1340,W,12,0,INK)
def flat(a,b,d):
    def f(c):
        grad(c,a,b);random.seed(2)
        for i in range(14):O(c,random.random()*W,random.random()*1300,random.randint(20,90),'#ffffff',a=.06)
        R(c,0,1330,W,600,0,d);R(c,0,1330,W,12,0,INK,a=.4)
    return f
def blue(c):
    c.set_source_rgba(*rgb('#1b4f9c'));c.paint()
    for i in range(0,W,60):R(c,i,0,2,H,0,'#ffffff',a=.13)
    for i in range(0,H,60):R(c,0,i,W,2,0,'#ffffff',a=.13)
    R(c,0,1330,W,600,0,'#123670');R(c,0,1330,W,12,0,INK,a=.4)
F.BG.update(hook=yard,thuoc=flat('#f2b632','#f7d774','#b9761a'),do=blue,tinh=blue,tien=flat('#b3262e','#e85a4a','#6d1219'),buoc=flat('#1f7a63','#49b08f','#12493b'),cta=ctabg,don=flat('#3b2a6b','#7d5bb5','#24184a'),uot=flat('#1d7fa8','#7cc7dd','#125270'))
SAND,SD,SL='#f2c14e','#cf9530','#ffdf8a'
def heap(c,x,y,w,h,mood,t,s=1.3):
    c.new_path();c.move_to(x-w,y);c.curve_to(x-w*.6,y-h*.35,x-w*.35,y-h,x,y-h);c.curve_to(x+w*.35,y-h,x+w*.6,y-h*.35,x+w,y);c.close_path();fs(c,SAND,INK,10)
    c.new_path();c.move_to(x+w*.1,y-6);c.curve_to(x+w*.3,y-h*.4,x+w*.2,y-h*.8,x+w*.05,y-h+8);c.curve_to(x+w*.4,y-h*.9,x+w*.6,y-h*.3,x+w-14,y-6);c.close_path();fs(c,SD)
    if mood:face(c,x,y-h*.56,s,mood,t)
def wheel(c,x,y,r,a=0):
    O(c,x,y,r,'#2a2530',INK,8);O(c,x,y,r*.55,'#c9ced6',INK,6)
    for i in range(5):O(c,x+r*.33*math.cos(a+i*1.257),y+r*.33*math.sin(a+i*1.257),r*.08,INK)
def rear(c,x,y,t,mood,lvl=1):
    heap(c,x,y-150,360,290*lvl,mood,t,1.7)
    for k in(-1,1):R(c,x+k*300-85,y+230,170,210,34,'#2a2530',INK,9);[R(c,x+k*300-70,y+255+j*42,140,14,4,'#4b4552') for j in range(4)]
    P(c,[(x-410,y-170),(x+410,y-170),(x+385,y+240),(x-385,y+240)],'#d9342b',INK,12)
    for i in range(5):R(c,x-330+i*150,y-140,60,350,6,'#b3221d')
    R(c,x-430,y-190,860,48,10,'#f0564b',INK,10);R(c,x-400,y+225,800,60,8,'#37323f',INK,9)
    for k in(-1,1):R(c,x+k*330-50,y+236,100,38,8,'#ffcf3a' if math.sin(t*9)>0 else '#a86a12',INK,6)
def side(c,x,y,s,t,sand=1,tilt=0,v=0):
    c.save();c.translate(x,y+math.sin(t*14)*2*(v>0));c.scale(s,s)
    R(c,-300,-20,600,36,6,'#37323f',INK,7)
    c.save();c.translate(-290,-20);c.rotate(-tilt)
    if sand:c.new_path();c.move_to(20,-150);c.curve_to(120,-215,290,-215,380,-150);c.close_path();fs(c,SAND,INK,8)
    P(c,[(0,-160),(400,-160),(390,0),(10,0)],'#d9342b',INK,9);[R(c,60+i*90,-140,30,125,4,'#b3221d') for i in range(4)]
    c.restore()
    P(c,[(130,10),(130,-200),(230,-200),(290,-100),(320,-90),(320,10)],'#ffffff',INK,9);P(c,[(155,-175),(220,-175),(262,-100),(155,-100)],'#8fd3ea',INK,6);R(c,292,-50,30,24,5,'#ffcf3a',INK,5)
    for k in(-200,-90,230):wheel(c,k,36,48,t*v)
    c.restore()
def tape(c,x0,y0,x1,y1,h=64):
    n=math.hypot(x1-x0,y1-y0);c.save();c.translate(x0,y0);c.rotate(math.atan2(y1-y0,x1-x0));R(c,0,-h/2,n,h,4,'#ffe14a',INK,7)
    for i in range(1,int(n/22)):R(c,i*22,-h/2,4,h*(.6 if i%5==0 else .32),0,INK)
    for i in range(1,int(n/110)+1):T(c,str(i),i*110-16,h*.36,26,'#c8302f')
    R(c,n-12,-h/2-8,16,h+22,3,'#aeb6bf',INK,5);c.restore()
IX,IY,IZ=118,62,250
def iso(x,y,z,cx=470,cy=640):return cx+(x*IX-y*IX*1.25),cy+(x*IY+y*IY*1.35)-z*IZ
def bed(c,t,lv,full=0):
    I=lambda *a:iso(*a)
    P(c,[I(0,0,0),I(4,0,0),I(4,2,0),I(0,2,0)],'#8d2019',INK,8)
    P(c,[I(0,0,0),I(0,0,.95),I(0,2,.95),I(0,2,0)],'#b3221d',INK,8);P(c,[I(0,0,0),I(0,0,.95),I(4,0,.95),I(4,0,0)],'#c92d25',INK,8)
    if lv>0:
        P(c,[I(0,0,lv),I(4,0,lv),I(4,2,lv),I(0,2,lv)],SL,INK,7);random.seed(5)
        for _ in range(60):q=I(random.random()*3.9+.05,random.random()*1.9+.05,lv);O(c,*q,3,SD)
    for a,b,col in(((0,2),(4,2),SAND),((4,2),(4,0),SD)):
        if lv>0:P(c,[I(*a,0),I(*a,lv),I(*b,lv),I(*b,0)],col,INK,7)
        P(c,[I(*a,0),I(*a,.95),I(*b,.95),I(*b,0)],'#ffffff',INK,7,.22)
def dim(c,a,b,txt,u,off,al='c'):
    if u<=0:return
    x=a[0]+(b[0]-a[0])*u;y=a[1]+(b[1]-a[1])*u;L(c,[a,(x,y)],INK,26);L(c,[a,(x,y)],'#ffe14a',15)
    for q in(a,(x,y)):O(c,*q,17,'#ffe14a',INK,6)
    if u>.8:k=back((u-.8)/.2);mx,my=(a[0]+b[0])/2+off[0],(a[1]+b[1])/2+off[1];T(c,txt,mx,my,84*max(.1,k),'#ffe14a',al,o=INK,ow=20)
def ttl(c,t,a,b,z=112):
    k=back(t/.3);c.save();c.translate(540,290);c.scale(k,k);T(c,b,0,76,z,'#ffe14a',o=INK,ow=22);T(c,a,0,-66,62,o=INK,ow=16);c.restore()
def scene2(c,id,t,p,amp,T0):
    if id=='hook':
        z=1.12-.1*ease(t/1.6);c.save();c.translate(540,950);c.scale(z,z);c.translate(-540,-950)
        for i in range(70):
            u=(t*1.15+i*.137)%1;O(c,540+math.sin(i*7.3)*(60+60*u),330+u*330,5+i%4*2.5,SL if i%3 else SD)
        rear(c,540,930,t,'sly' if t<p[1][0] else 'scare',.9+.1*ease(t/2));c.restore()
        s=t-p[1][0]
        if s>.35:
            k=1+1.5*(1-ease((s-.35)/.16));c.save();c.translate(300,880);c.rotate(-.1);c.scale(k,k);R(c,-190,-110,380,230,12,'#fff8e6',INK,9);T(c,'PHIẾU GHI',0,-45,42,'#6a5a66');T(c,'5,5 m³',0,65,100,INK);c.restore()
        s-=(p[1][1]-p[1][0])*.62
        if s>0:
            k=1+1.5*(1-ease(s/.16));c.save();c.translate(770,1010);c.rotate(.08);c.scale(k,k);R(c,-190,-110,380,230,12,'#ffe14a',INK,9);T(c,'THỰC NHẬN?',0,-45,42,'#8a1f18');T(c,'4,8 m³',0,65,100,'#c8302f');c.restore()
        ttl(c,t+.3,'XE CÁT NÀY','ĐỦ KHỐI KHÔNG?',108);src(c,'Ví dụ minh họa',1352)
    elif id=='thuoc':
        u=ease((t-.25)/.7);tape(c,330,760,330+700*u,690,110) if u>0 else 0
        R(c,180,640,230,230,50,'#c8302f',INK,12);O(c,295,755,70,'#ffffff',INK,9);T(c,'5m',295,778,60,INK)
        T(c,'VŨ KHÍ PHÁ ÁN',540,300,100,'#ffffff',o=INK,ow=22);T(c,'thước dây, có sẵn ở nhà',540,400,50,'#8a1f18',o='#fff8e6',ow=12)
        host(c,540,1110,1.1,T0,amp,False)
    elif id=='do':
        a,b=p[0];d=b-a;T(c,'ĐO LÒNG THÙNG XE',540,290,84,o=INK,ow=20);c.save();c.translate(0,60);bed(c,t,.6*ease((t+.3)/.6))
        I=iso;e=lambda q:ease((t-a-d*q)/.45)
        x,y=I(0,2,0),I(4,2,0);dim(c,(x[0]-20,x[1]+46),(y[0]-20,y[1]+46),'4 m',e(.28),(-110,95))
        x,y=I(4,2,0),I(4,0,0);dim(c,(x[0]+20,x[1]+46),(y[0]+20,y[1]+46),'2 m',e(.5),(110,90))
        x,y=I(0,2,0),I(0,2,.6);dim(c,(x[0]-34,x[1]),(y[0]-34,y[1]),'0,6 m',e(.76),(20,-110));c.restore();src(c,'Ví dụ minh họa. Đo phần cát, không đo thành xe',1300)
    elif id=='tinh':
        k=p[0][0];x=70
        for i,(s,col) in enumerate((('4','#fff'),('×','#8fd3ea'),('2','#fff'),('×','#8fd3ea'),('0,6','#fff'),('=','#8fd3ea'))):
            u=back((t-k+.1-i*.12)/.2)
            c.save();c.translate([110,212,314,416,560,708][i],330);u>0 and (c.scale(u,u),T(c,s,0,0,100,'#ffffff' if len(col)<5 else col,o=INK,ow=18));c.restore()
        u=back((t-k-.8)/.25);c.save();c.translate(856,330);u>0 and (c.scale(u,u),T(c,'4,8',0,0,130,'#ffe14a',o=INK,ow=22));c.restore()
        def row(y,v,lab,col,ghost=0):
            T(c,lab,90,y-95,50,'#ffffff','l',o=INK,ow=12)
            for i in range(6):
                w=min(1,max(0,5.5-i));g=min(1,max(0,v-i));X=90+i*160
                if w>0 and ghost:R(c,X,y-70,145*w,145,0,'#c8302f',a=.85 if math.sin(t*10)>-.3 else .4)
                if g>0:R(c,X,y-70,145*g,145,0,col,None);R(c,X,y-70+118,145*g,27,0,SD)
                if w>0:R(c,X,y-70,145*w,145,0,None,INK,8)
        q=t-k-.9;u=ease(q/.8);row(600,5.5*ease((t+.1)/.6),'Phiếu ghi 5,5 khối',SAND)
        if q>0:row(900,4.8*u,'Thực nhận 4,8 khối',SAND,t>p[1][0])
        s=t-p[1][0]-.3;F.stamp(c,s,540,1140,'HỤT 0,7 KHỐI','#c8302f',104);src(c,'Ví dụ minh họa',1310)
    elif id=='tien':
        n=10 if t>p[1][0] else 1;k=ease((t-p[0][0]-1.5)/.8)*210000
        if n==10:k=210000+1890000*ease((t-p[1][0])/1.1)
        ttl(c,t,'MỖI XE MẤT' if n==1 else '10 XE BAY MẤT','−'+f'{int(round(k/1e4)*1e4):,}'.replace(',','.')+' đ',118 if n==1 else 104)
        if n==1:
            side(c,540-1000*(1-ease(t/.6)),1120,1.35,t,v=9 if t<.6 else 0)
            for i in range(9):
                u=(t*.7+i/9)%1
                if t>1.2:money(c,330+math.sin(i*2.2)*160+u*60,820-u*380,math.sin(i+t*3)*.7,1.1)
        else:
            s=t-p[1][0]
            for i in range(10):
                u=ease((s-i*.07)/.3);side(c,225+i%2*600-1300*(1-u),560+i//2*178,.56,t+i,v=8)
            for i in range(14):
                u=(t*.8+i/14)%1;money(c,80+i*71,1250-u*850,math.sin(i+t*4)*.8,.9)
        src(c,'0,7 khối × 300.000 đ. Giá cát vàng một đại lý TP.HCM, 12/2026',1385) if 0 else src(c,'Cát vàng 300.000 đ/m³: giá một đại lý TP.HCM, 12/2026',1345)
    elif id=='don':
        ttl(c,t,'COI CHỪNG','ĐÁY GIẢ');x0,x1,y0,y1=130,950,640,1180;q=t-p[1][0];hit=t-p[2][0]-(p[2][1]-p[2][0])*.42
        sh=math.sin(hit*70)*10*math.exp(-hit*8) if hit>0 else 0;c.save();c.translate(sh,0)
        for k in(250,400,830):wheel(c,k,1265,70)
        R(c,90,1185,900,44,8,'#37323f',INK,8)
        R(c,x0,y0,x1-x0,y1-y0,0,'#7d1a14',INK,10);xr=ease((t-1.2)/.6)
        c.new_path();c.move_to(x0+5,y0+20);c.curve_to(350,y0-90,730,y0-90,x1-5,y0+20);c.line_to(x1-5,y1-190*1 if 1 else 0);c.line_to(x0+5,y1-190);c.close_path();fs(c,SAND,INK,8)
        R(c,x0+5,y1-190,x1-x0-10,185,0,'#241a3a');R(c,x0+5,y1-204,x1-x0-10,26,0,'#9aa3ad',INK,6)
        for i in range(6):R(c,x0+60+i*140,y1-176,18,172,0,'#6a7480',INK,4)
        a=.0 if xr>=1 else 1-xr
        if a>0:R(c,x0,y0+15,x1-x0,y1-y0-15,0,'#d9342b',INK,10,a)
        if xr>.8:T(c,'RỖNG!',540,y1-62,92,'#ffe14a',o=INK,ow=18);face(c,300,y0+110,1.1,'sly' if hit<0 else 'scare',t)
        if q>-.1:
            d=ease(q/.5)*130 if hit<0 else 130+ease(hit/.12)*205
            X=640;L(c,[(X,y0-420+d),(X,y0+12+d)],INK,30);L(c,[(X,y0-420+d),(X,y0+12+d)],'#cfd6dd',17);O(c,X,y0-425+d,34,'#f2bd93',INK,8)
            if hit>0:
                for i in range(8):an=i*.785;r=50+60*ease(hit/.2);L(c,[(X+math.cos(an)*r,y1-206+math.sin(an)*r*.7),(X+math.cos(an)*(r+46),y1-206+math.sin(an)*(r+46)*.7)],'#ffe14a',12)
                T(c,'CỘP!',X+150,y1-250,90*back(hit/.2),'#ffffff',o=INK,ow=20)
        c.restore();src(c,'Minh họa. Không phải xe nào cũng vậy, kiểm tra cho chắc',1352)
    elif id=='uot':
        ttl(c,t,'MUA THEO TẤN?','COI CHỪNG CÁT ƯỚT',92);q=t-p[1][0]-1.2;u=ease(q/1.2)*(1 if q>0 else 0);tl=.13*u+.012*math.sin(t*3)
        for i in range(26):v=(t*1.1+i*.17)%1;L(c,[(640+i%9*45,470+v*260),(632+i%9*45,500+v*260)],'#e6fbff',7) if u>0 else 0
        P(c,[(540,700),(430,1300),(650,1300)],'#37323f',INK,10);c.save();c.translate(540,700);c.rotate(tl);R(c,-400,-14,800,28,10,'#ffe14a',INK,8);c.restore()
        for k,nm in((-1,'CÁT KHÔ'),(1,'CÁT ƯỚT')):
            X=540+k*330;Y=700+k*math.sin(tl)*390+150;[L(c,[(X+k*50,Y-150),(X+j*150,Y+170)],INK,6) for j in(-1,1)]
            heap(c,X,Y+170,160,190,'calm' if k<0 else ('scare' if u>0 else 'calm'),t,.85)
            if k>0 and u>0:
                c.save();c.new_path();c.arc(X,Y+90,150,0,7);c.restore()
                for j in range(5):O(c,X-90+j*45,Y+150+((t*70+j*30)%60),9,'#8fe0ff',INK,4,ry=13)
            R(c,X-175,Y+166,350,30,10,'#e07b39',INK,8);T(c,nm,X,Y+250,48,o=INK,ow=12)
        if q>1.5:k=back((q-1.5)/.3);c.save();c.translate(540,545);c.scale(k,k);R(c,-260,-70,520,130,22,'#fff8e6',INK,9);T(c,'NẶNG HƠN 15–25%',0,15,50,'#c8302f');c.restore()
        s=t-p[2][0]-(p[2][1]-p[2][0])*.6;F.stamp(c,s,540,560,'CHỐT THEO KHỐI','#1f8f4e',98);src(c,'Nguồn: satthepxaydungmiennam.vn',1352)
    elif id=='buoc':
        T(c,'3 BƯỚC KHỎI MẤT TIỀN',540,250,80,'#ffe14a',o=INK,ow=20)
        a,b=p[0];st=[a+(b-a)*.38,p[1][0],p[2][0]]
        for i in range(3):
            y=330+i*330;u=back((t-st[i]+.1)/.3);on=t>=st[i]-.1
            R(c,60,y,960,300,28,'#fff8e6' if on else '#1a6250',INK,10)
            if not on:T(c,str(i+1),540,y+200,150,'#2f8f74');continue
            q=t-st[i];c.save();c.rectangle(64,y+4,952,292);c.clip()
            if i==0:
                w=ease(q/1.1);h=110*(1-w)
                c.new_path();c.move_to(330,y+170);c.curve_to(480,y+170-h*1.6,700,y+170-h*1.6,960,y+170);c.line_to(960,y+235);c.line_to(330,y+235);c.close_path();fs(c,SAND,INK,8)
                R(c,320,y+190,650,90,0,'#d9342b',INK,9);x=340+600*w;L(c,[(x,y+165),(x+50,y+20)],INK,26);L(c,[(x,y+165),(x+50,y+20)],'#a96d35',14);R(c,x-60,y+150,120,22,4,'#a96d35',INK,6)
            elif i==1:
                R(c,320,y+60,650,220,0,'#d9342b',INK,9);R(c,360,y+60,570,180,0,'#7d1a14',INK,7);R(c,363,y+150,564,87,0,SAND);w=ease(q/.7);tape(c,364,y+125,364+562*w,y+125,50) if w>.05 else 0
            else:
                w=ease((q-.6)/.8);side(c,640,y+215,.82,t,1,.55*w)
                if w>.3:
                    for j in range(26):v=(t*1.8+j*.19)%1;O(c,372-v*30+math.sin(j*5)*16,y+150+v*115,6+j%3*3,SAND)
            c.restore();O(c,175,y+150,82*max(.05,u),'#c8302f',INK,10);T(c,str(i+1),175,y+190,110*max(.05,u))
            if q>.75:L(c,[(228,y+232),(250,y+256),(294,y+200)],INK,34);L(c,[(228,y+232),(250,y+256),(294,y+200)],'#7dff9a',18)
    elif id=='cta':
        T(c,'TỪNG BỊ HỤT KHỐI',540,230,92,'#ffe14a',o=INK,ow=22);T(c,'CHƯA?',540,360,130,'#ffffff',o=INK,ow=24)
        side(c,540,690,1.25,t);face(c,400,560,1.0,'scare',t)
        host(c,540,1150,1.2,T0,amp);T(c,'Giọng đọc AI. Ví dụ minh họa, giá đổi theo ngày và nơi bán.',540,1650,29,b=False,o=INK,ow=7)
    if id in('don','uot','hook','do','tinh','tien','buoc'):host(c,540,1790,.66,T0,amp,False)
F.scene=scene2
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
