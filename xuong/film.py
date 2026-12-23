import cairocffi as C,math,json,sys,subprocess,numpy as np,soundfile as sf,random,os
W,H=1080,1920;TL=json.load(open('tl.json'))
v,sr=sf.read('voice.wav');n=int(len(v)/sr*30)+1
AMP=np.array([np.sqrt(np.mean(v[int(i*sr/30):int((i+1)*sr/30)]**2)+1e-9) for i in range(n)]);AMP=np.clip(AMP/.16,0,1)
INK='#1d1420'
def rgb(h,a=1):h=h.lstrip('#');return tuple(int(h[i:i+2],16)/255 for i in(0,2,4))+(a,)
def cl(x,a=0,b=1):return max(a,min(b,x))
def ease(x):x=cl(x);return 1-(1-x)**3
def back(x):x=cl(x);c=1.9;return 1+(c+1)*(x-1)**3+c*(x-1)**2
def fs(c,f=None,s=None,w=6,a=1):
    if f:c.set_source_rgba(*rgb(f,a));c.fill_preserve() if s else c.fill()
    if s:c.set_source_rgba(*rgb(s,a));c.set_line_width(w);c.stroke()
def P(c,pts,f=None,s=None,w=6,a=1,close=True):
    c.new_path();c.move_to(*pts[0]);[c.line_to(*p) for p in pts[1:]]
    if close:c.close_path()
    fs(c,f,s,w,a)
def R(c,x,y,w,h,r=0,f=None,s=None,lw=6,a=1):
    c.new_path()
    if r:
        for cx,cy,q in((x+w-r,y+r,-.5),(x+w-r,y+h-r,0),(x+r,y+h-r,.5),(x+r,y+r,1)):c.arc(cx,cy,r,q*math.pi,(q+.5)*math.pi)
        c.close_path()
    else:c.rectangle(x,y,w,h)
    fs(c,f,s,lw,a)
def O(c,x,y,r,f=None,s=None,w=6,ry=None,a=1):
    c.new_path();c.save();c.translate(x,y);c.scale(1,(ry or r)/r);c.arc(0,0,r,0,7);c.restore();fs(c,f,s,w,a)
def L(c,pts,s,w,a=1):
    c.set_line_cap(1);c.set_line_join(1);P(c,pts,None,s,w,a,False)
def font(c,z,b=True):c.select_font_face('Be Vietnam Pro ExtraBold' if b else 'Be Vietnam Pro SemiBold');c.set_font_size(z)
def T(c,t,x,y,z,f='#ffffff',al='c',b=True,o=None,ow=0,a=1):
    font(c,z,b);w=c.text_extents(t)[4]
    if al=='c':x-=w/2
    elif al=='r':x-=w
    c.new_path();c.move_to(x,y);c.text_path(t)
    if o:c.set_line_join(1);c.set_source_rgba(*rgb(o,a));c.set_line_width(ow);c.stroke_preserve()
    c.set_source_rgba(*rgb(f,a));c.fill();return w
def face(c,x,y,s,mood,t,talk=0):
    bl=(t%2.7)<.1;d=math.sin(t*1.7)*4*s
    for k in(-1,1):
        ex=x+k*36*s
        O(c,ex,y,25*s,'#ffffff',INK,5*s,ry=(3 if bl else 28)*s)
        if not bl:O(c,ex+d,y+3*s,11*s,INK)
        q={'calm':0,'sly':14,'mad':16,'scare':-14}[mood]
        L(c,[(ex-24*s,y-(38-k*q*.6)*s),(ex+24*s,y-(38+k*q*.6)*s)],INK,9*s)
    if mood=='sly':
        c.new_path();c.move_to(x-28*s,y+50*s);c.curve_to(x-5*s,y+68*s,x+22*s,y+62*s,x+36*s,y+42*s);c.set_source_rgba(*rgb(INK));c.set_line_width(8*s);c.stroke()
    elif mood=='calm':
        c.new_path();c.arc(x,y+42*s,24*s,.15*math.pi,.85*math.pi);c.set_source_rgba(*rgb(INK));c.set_line_width(8*s);c.stroke()
    else:O(c,x,y+60*s,20*s,'#7a1f2b',INK,6*s,ry=(16 if mood=='scare' else 12)*s)
def host(c,x,y,s,t,amp,glass=True,point=0):
    c.save();c.translate(x,y+math.sin(t*3)*5);c.scale(s,s);c.rotate(math.sin(t*2)*.02)
    # áo khoác
    c.new_path();c.move_to(-230,800);c.line_to(-230,420);c.curve_to(-225,200,-150,150,-70,140);c.line_to(70,140);c.curve_to(150,150,225,200,230,420);c.line_to(230,800);c.close_path();fs(c,'#c98a4b',INK,9)
    P(c,[(60,140),(110,155),(222,420),(225,796),(120,796)],'#a96d35')
    P(c,[(-62,135),(0,270),(62,135)],'#ffffff',INK,7);P(c,[(-14,165),(14,165),(22,250),(0,280),(-22,250)],'#c8302f',INK,5)
    P(c,[(-70,128),(-120,165),(-60,260),(-5,275)],'#dba263',INK,8);P(c,[(70,128),(120,165),(60,260),(5,275)],'#b87a3f',INK,8)
    R(c,-42,90,84,70,20,'#d99a6c',INK,8)
    for k in(-1,1):O(c,k*122,5,24,'#eab38a',INK,8)
    c.new_path();c.move_to(-118,-60);c.curve_to(-125,60,-80,128,0,128);c.curve_to(80,128,125,60,118,-60);c.close_path();fs(c,'#f2bd93',INK,9)
    c.new_path();c.move_to(70,-60);c.curve_to(80,50,50,110,10,122);c.curve_to(85,118,118,50,112,-60);c.close_path();fs(c,'#e0a077')
    bl=(t%3.1)<.1
    for k in(-1,1):
        O(c,k*46,0,24,'#ffffff',INK,5,ry=3 if bl else 27)
        if not bl:O(c,k*46+6*math.sin(t*1.3),3,11,INK)
        L(c,[(k*46-26,-44-k*4-amp*8),(k*46+26,-44+k*4-amp*8)],INK,11)
    c.new_path();c.move_to(-4,10);c.curve_to(22,30,18,44,-8,42);c.set_source_rgba(*rgb(INK));c.set_line_width(7);c.stroke()
    O(c,0,80,30,'#7a1f2b',INK,7,ry=5+amp*24)
    if amp>.3:R(c,-18,80-amp*18,36,8,3,'#ffffff')
    # nón bảo hộ
    c.new_path();c.arc(0,-70,132,math.pi,0);c.close_path();fs(c,'#f7c21b',INK,9)
    c.new_path();c.arc(0,-70,126,-.42*math.pi,0);c.line_to(60,-70);c.curve_to(75,-120,62,-165,38,-190);c.close_path();fs(c,'#dc9e0c')
    R(c,-22,-212,44,135,18,'#ffdb5c',INK,7);R(c,-160,-86,320,32,16,'#f7c21b',INK,8)
    if glass:
        c.save();c.translate(215,60+math.sin(t*2.4)*18);c.rotate(.25);L(c,[(0,70),(0,230)],INK,40);L(c,[(0,74),(0,226)],'#8a3b2a',26)
        O(c,0,0,78,'#bfe9f2',INK,22,a=1);O(c,0,0,70,None,'#e9e4da',8);L(c,[(-35,-10),(-5,-42)],'#ffffff',12)
        O(c,-8,180,40,'#f2bd93',INK,8,ry=34);c.restore()
    c.restore()
def stamp(c,t,x,y,txt,col,z=120):
    if t<0:return
    k=1+2.2*(1-ease(t/.16));c.save();c.translate(x,y);c.rotate(-.16);c.scale(k,k);font(c,z);w=c.text_extents(txt)[4]
    a=cl(t/.08);R(c,-w/2-44,-z*.85,w+88,z*1.55,18,'#fff8e6',col,14,a);R(c,-w/2-28,-z*.85+16,w+56,z*1.55-32,10,None,col,5,a);T(c,txt,0,z*.28,z,col,a=a);c.restore()
def head(c,t,a,b,col='#ffffff',bc='#ffe14a'):
    k=back(t/.35);c.save();c.translate(540,290);c.scale(k,k);T(c,a,0,-40,64,col,o=INK,ow=16);T(c,b,0,76,112,bc,o=INK,ow=22);c.restore()
def src(c,t,y=1352,col='#ffffff'):T(c,t,540,y,27,col,b=False,o=INK,ow=7)
def caption(c,T0):
    for s in TL:
        for a,b,x in s['p']:
            if a-.03<=T0<b+.14:
                z=62;font(c,z);ws=x.split();ls=[[]]
                for w in ws:
                    if c.text_extents(' '.join(ls[-1]+[w]))[4]>900:ls.append([])
                    ls[-1].append(w)
                if len(ls)==2 and len(ls[1])==1 and len(ls[0])>2:ls[1].insert(0,ls[0].pop())
                k=.8+.2*back((T0-a+.03)/.18);c.save();c.translate(540,1462);c.scale(k,k);y=-(len(ls)-1)*40+22
                for l in ls:
                    sp=c.text_extents('a a')[4]-2*c.text_extents('a')[4];font(c,z);W0=sum(c.text_extents(w)[4] for w in l)+sp*(len(l)-1);X=-W0/2
                    for w in l:
                        hi=(w.strip('!?,.').isupper() and len(w)>1) or w[0].isdigit()
                        X+=T(c,w,X,y,z,'#ffe14a' if hi else '#ffffff','l',o=INK,ow=18)+sp
                    y+=80
                c.restore()
# ---------- nền tĩnh
def night(c):
    g=C.LinearGradient(0,0,0,H);[g.add_color_stop_rgba(p,*rgb(q)) for p,q in((0,'#2b1450'),(.55,'#7b2f6b'),(.78,'#e0664f'),(1,'#e0664f'))];c.set_source(g);c.paint()
    random.seed(4)
    for _ in range(60):O(c,random.random()*W,random.random()*800,random.choice([2,3,4]),'#fff3d0',a=.7)
    O(c,860,520,95,'#ffe9b0')
    for x,w,h in((-20,200,420),(170,150,560),(310,230,350),(760,160,500),(910,200,640)):
        R(c,x,1500-h,w,h+100,0,'#4c2160')
        for i in range(int(w/50)):
            for j in range(int(h/70)):
                if random.random()<.35:R(c,x+18+i*48,1500-h+30+j*66,20,30,0,'#ffc46b',a=.8)
    L(c,[(250,1500),(250,640)],'#33153f',18);L(c,[(60,700),(640,700)],'#33153f',14);L(c,[(250,600),(60,700)],'#33153f',6);L(c,[(250,600),(640,700)],'#33153f',6);L(c,[(560,700),(560,860)],'#33153f',5);R(c,520,860,80,50,4,'#33153f')
    P(c,[(0,1420),(300,1380),(700,1410),(1080,1370),(1080,1920),(0,1920)],'#2a1233')
def wall(col,dk):
    def f(c):
        c.set_source_rgba(*rgb(col));c.paint()
        for i in range(9):R(c,0,440+i*110,W,6,0,'#ffffff',a=.28)
        R(c,0,1330,W,590,0,dk);R(c,0,1330,W,14,0,INK,a=.35)
        g=C.RadialGradient(540,820,120,540,900,950);g.add_color_stop_rgba(0,1,1,1,.28);g.add_color_stop_rgba(1,0,0,0,.28);c.set_source(g);c.paint()
    return f
def sand(c):
    g=C.LinearGradient(0,0,0,H);g.add_color_stop_rgba(0,*rgb('#f08a3c'));g.add_color_stop_rgba(.7,*rgb('#f8cf6a'));c.set_source(g);c.paint()
    c.new_path();c.move_to(0,1330);c.curve_to(300,1230,560,1380,1080,1260);c.line_to(1080,1920);c.line_to(0,1920);fs(c,'#b8622b');c.new_path();c.move_to(0,1560);c.curve_to(400,1480,700,1640,1080,1520);c.line_to(1080,1920);c.line_to(0,1920);fs(c,'#8d4520')
def split(c):
    c.set_source_rgba(*rgb('#39a7c9'));c.paint()
    for x,w,h in((60,130,260),(230,170,360),(800,200,310)):
        R(c,x,850-h,w,h,0,'#d9eef3',INK,7)
        for j in range(int(h/60)):R(c,x+16,850-h+22+j*58,w-32,26,0,'#5b8ea3')
    R(c,0,850,W,50,0,'#37323f')
    P(c,[(0,900),(W,900),(W,H),(0,H)],'#8f3c2e')
    P(c,[(0,1330),(0,1050),(170,980),(330,1060),(520,960),(760,1050),(920,970),(1080,1040),(1080,1330)],'#b9b1b5',INK,8);P(c,[(520,960),(760,1050),(700,1330),(560,1330)],'#8f878e');P(c,[(170,980),(330,1060),(290,1330),(190,1330)],'#8f878e')
    R(c,0,1330,W,600,0,'#4a1f1c');R(c,0,892,W,16,0,INK)
def paper(c):
    c.set_source_rgba(*rgb('#2f8f6f'));c.paint()
    for i in range(0,W,90):R(c,i,0,3,H,0,'#ffffff',a=.1)
    for i in range(0,H,90):R(c,0,i,W,3,0,'#ffffff',a=.1)
    R(c,86,432,924,900,26,INK,a=.35);R(c,70,412,924,900,26,'#fff8e6',INK,10);R(c,400,376,264,84,20,'#c8302f',INK,9);R(c,0,1580,W,400,0,'#1d5f4a')
def ctabg(c):
    c.set_source_rgba(*rgb('#c8302f'));c.paint();c.save();c.translate(540,1250)
    for i in range(12):
        c.rotate(math.pi/6);P(c,[(0,0),(1900,-230),(1900,230)],'#db4a3c')
    c.restore()
BG={'hook':night,'thep':wall('#2a9d9a','#15605f'),'ximang':wall('#e9963a','#9c5514'),'da':wall('#7a4bb0','#41226b'),'cat':sand,'vi':split,'meo':paper,'cta':ctabg};cache={}
def bg(i):
    if i not in cache:s=C.ImageSurface(C.FORMAT_RGB24,W,H);BG[i](C.Context(s));cache.clear();cache[i]=s
    return cache[i]
# ---------- cảnh
def arms(c,x,y,w,t):
    for k in(-1,1):L(c,[(x+k*w,y),(x+k*(w+60),y+50),(x+k*(w+30),y+110)],INK,20)
def plate(c,x,y,a,b,k=1):
    c.save();c.translate(x,y);c.scale(k,k);R(c,-215,-70,430,150,14,'#ffffff',INK,9);T(c,a,0,22,80,INK);T(c,b,0,62,32,'#6a5a66',b=False);c.restore()
def steel(c,x,y,s,t,mood):
    c.save();c.translate(x,y+abs(math.sin(t*3))*-6);c.scale(s,s)
    for k in(-1,1):L(c,[(k*70,210),(k*70,290),(k*100,290)],INK,22)
    for i in range(9):
        yy=190-i*46;O(c,0,yy,205,'#8fa3b5' if i%2 else '#b6c6d3',INK,7,ry=52)
    O(c,0,-178,205,'#c9d6e0',INK,7,ry=52);O(c,0,-178,120,'#3b4858',INK,7,ry=28)
    c.new_path();c.arc(150,-10,10,0,7);R(c,-195,-120,38,290,18,'#e8f0f5',a=.6)
    face(c,0,20,1.35,mood,t);c.restore()
def bag(c,x,y,s,t,mood,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    for k in(-1,1):L(c,[(k*60,150),(k*60,215),(k*92,215)],INK,20)
    c.new_path();c.move_to(-140,-170);c.curve_to(-60,-150,60,-150,140,-170);c.curve_to(165,-50,165,60,145,165);c.curve_to(60,185,-60,185,-145,165);c.curve_to(-165,60,-165,-50,-140,-170);c.close_path();fs(c,'#e8d9bf',INK,9)
    P(c,[(95,-158),(140,-166),(152,0),(140,160),(88,168),(108,0)],'#c9b491');L(c,[(-128,-140),(128,-140)],'#8d7a5c',5)
    R(c,-150,70,300,66,0,'#2e6fb5',INK,5);T(c,'XI MĂNG',0,119,48);face(c,0,-50,1.05,mood,t);c.restore()
def stone(c,x,y,s,t,mood):
    c.save();c.translate(x,y);c.scale(s,s);q=[(-170,60),(-150,-90),(-50,-165),(80,-150),(165,-60),(170,70),(90,160),(-80,165)]
    P(c,q,'#b4b0bd',INK,10);P(c,[(80,-150),(165,-60),(170,70),(90,160),(60,40)],'#8a8496');P(c,[(-150,-90),(-50,-165),(0,-110),(-90,-60)],'#d8d5de');face(c,-10,-10,1.3,mood,t);c.restore()
def truck(c,x,y,s,f='#ffffff',o=INK,load=None,a=1):
    c.save();c.translate(x,y);c.scale(s,s);R(c,-60,-34,74,46,4,f,o,5,a)
    if load:P(c,[(-58,-34),(-24,-62),(12,-34)],load,o,4)
    P(c,[(18,12),(18,-24),(42,-24),(60,-4),(60,12)],f,o,5,a)
    for k in(-36,-8,42):O(c,k,18,12,o,a=a)
    c.restore()
def money(c,x,y,r,s=1):
    c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);R(c,-62,-32,124,64,6,'#49b38a',INK,6);O(c,0,0,19,'#d4f2e2',INK,4);c.restore()
def scene(c,id,t,p,amp,T0):
    if id=='hook':
        sw=math.sin(t*1.6)*260;P(c,[(1080,120),(340+sw,1400),(760+sw,1400)],'#ffef9a',a=.22)
        for i in range(16):
            u=(t*.55+i/16)%1;money(c,540+math.sin(i*2.4+u*5)*(90+330*u),990-u*620,math.sin(i+t*3)*.8,.75+.4*u)
        c.save();c.translate(540,1070+math.sin(t*22)*4);
        c.new_path();c.move_to(-270,-130);c.line_to(250,-165);c.line_to(285,-60);c.line_to(-270,-60);c.close_path();fs(c,'#6e3320',INK,10)
        R(c,-280,-95,560,300,44,'#a24f2c',INK,11);R(c,-258,-72,516,254,32,None,'#d98a58',5);R(c,140,10,170,92,30,'#7f3a22',INK,9);O(c,188,56,18,'#f7c21b',INK,6);face(c,-70,40,1.5,'scare',t);c.restore()
        head(c,t+.3,'XÂY NHÀ 2 TỶ','BAY 120 TRIỆU?')
        k=ease((t-p[0][0]-.3)/2.6);t<p[1][0]-.1 and T(c,'−'+f'{int(120e6*k/1e5)*100000:,}'.replace(',','.')+' đ',540,1345,74,'#ff8f7a',o=INK,ow=18)
        t<p[1][0]-.1 and src(c,'Phép tính minh họa: vật liệu chiếm 60% (Báo Văn Hóa, 11/2026)',1600)
        u=ease((t-p[1][0]+.15)/.35);host(c,250-900*(1-u),1560,1.15,T0,amp) if u>0 else 0
    elif id=='thep':
        head(c,t,'NGHI PHẠM SỐ 1','THÉP');x=540-900*(1-ease(t/.5))+ (ease((t-p[3][1]+.05)/.35)*1000)
        steel(c,x,800,1.05,t,'calm');arms(c,x,860,200,t)
        u=back((t-p[1][0]-.4)/.3);plate(c,x,1010,'14.920','đồng/kg, cuộn CB240',max(0,u)) if u>0 else 0
        u=ease((t-p[2][0])/.5)
        if u>0:
            R(c,130,1150,820,160,18,'#10292f',INK,8);T(c,'6/11',180,1290,32,'#a9d8d8','l',False);T(c,'17/12',900,1290,32,'#a9d8d8','r',False);L(c,[(190,1215),(190+700*u,1215)],'#7dffb0',12);O(c,190+700*u,1215,16,'#ffffff')
        stamp(c,t-p[3][0]-.1,540,625,'VÔ TỘI','#1f8f4e',130);src(c,'Nguồn: SteelOnline 17/12/2026, Index.vn 6/11/2026',1352)
    elif id=='ximang':
        head(c,t,'NGHI PHẠM SỐ 2','XI MĂNG');a,b=p[1][0],p[1][1];hp=[a+(b-a)*q for q in(.5,.66,.86)]
        st=[(90,1180,0),(330,1040,hp[0]),(570,970,hp[1]),(810,900,hp[2])]
        for i,(x,y,h) in enumerate(st):
            u=1 if i==0 else back((t-h+.15)/.25)
            if u<=0:continue
            yy=1330-(1330-y)*u;R(c,x,yy,200,1330-yy,0,'#f7ead2',INK,9);R(c,x+150,yy+6,46,1330-yy-6,0,'#d9c4a0')
            if i and u>.9:T(c,['','T1','T5','T10'][i],x+85,y+75,54,INK);T(c,['','+100','+50','+50'][i],x+82,y+130,46,'#c8302f')
        i=sum(t>h for h in hp);x0,y0=st[i][0]+100,st[i][1];j=0
        if i:
            u=cl((t-hp[i-1])/.28);xa,ya=st[i-1][0]+100,st[i-1][1];x0=xa+(x0-xa)*u;y0=ya+(y0-ya)*u;j=math.sin(u*math.pi)*110
        bag(c,x0,y0-165-j,.78,t,'sly' if t<p[3][0] else 'scare',math.sin(t*9)*.05)
        T(c,'nghìn đồng/tấn, so với lần trước',90,620,32,'#ffffff','l',False,o=INK,ow=8) if hp[0]<t<p[3][0] else 0
        stamp(c,t-p[3][0],480,740,'TẠM GIỮ','#b0471a',120);src(c,'Vicem Hà Tiên (T10: một số loại). Nguồn: Báo Đầu Tư, ĐTCK, 2026')
    elif id=='da':
        head(c,t,'NGHI PHẠM SỐ 3','ĐÁ');a,b=p[1];u=ease((t-a-(b-a)*.62)/.5);base=1330;v=520+(770-520)*u;h=v*.83
        R(c,400,base-520*.83,280,520*.83,0,'#ffffff',INK,8,.9)
        if u>0:R(c,400,base-h,280,(v-520)*.83,0,'#ff6b4a',INK,8)
        R(c,60,base-520*.83-4,960,8,0,'#ffffff',a=.8);T(c,'hơn 500',70,base-520*.83+58,50,'#ffffff','l',o=INK,ow=12);T(c,'nghìn đồng/m³',70,base-520*.83+100,30,'#ffffff','l',False,o=INK,ow=8)
        sh=math.sin(t*60)*5*(0<u<1)
        if 0<u<1 or t>b:
            f=1 if 0<u<1 else .35
            for q,cc in((46,'#ff8a1f'),(26,'#ffe14a')):P(c,[(540-q*1.6,base-h-40),(540+q*1.6,base-h-40),(540+sh*3,base-h+ (150+30*math.sin(t*40))*f)],cc)
        stone(c,540+sh,base-h-125-12*math.sin(t*4),.92,t,'sly' if t<p[3][0] else 'scare')
        if u>.5:T(c,'750–780',1010,base-h+58,60,'#ffe14a','r',o=INK,ow=14);T(c,'nghìn đồng/m³',1010,base-h+100,30,'#ffffff','r',False,o=INK,ow=8)
        if t>p[2][0]:truck(c,-160+ (t-p[2][0])*240,1270,2.1,'#f7c21b',INK,'#b4b0bd')
        s=t-p[3][0]
        if s>0:
            y=-1000*(1-ease(s/.2))
            for i in range(8):R(c,90+i*125,430+y,26,900,6,'#37323f',INK,5)
        stamp(c,s-.15,540,900,'BẮT!','#c8302f',170);src(c,'Nguồn: lời nhà thầu, Báo Văn Hóa 11/2026, VietnamBiz 5/2026')
    elif id=='cat':
        g=p[1][0]-.1
        if t<g:
            k=back(t/.4);c.save();c.translate(540,820+10*math.sin(t*3));c.rotate(-.04);c.scale(k,k);R(c,-330,-460,690,960,8,INK,a=.35);R(c,-350,-480,700,960,8,'#f4e3bd',INK,9)
            T(c,'TRUY TÌM',0,-340,112,'#c8302f');R(c,-270,-290,540,480,0,'#d9bd86',INK,7);c.new_path();c.move_to(-210,185);c.curve_to(-120,60,-70,-120,0,-130);c.curve_to(80,-120,130,70,215,185);c.close_path();fs(c,'#f2c14e',INK,8);face(c,0,60,1.2,'scare',t);T(c,'CÁT XÂY DỰNG',0,290,70,INK);T(c,'Ai thấy ở đâu báo liền!',0,370,44,'#6a4a2a',b=False);c.restore()
        else:
            head(c,t-g,'CẦN 100 XE CÁT','CÓ HƠN 4 XE');u=t-p[2][0]
            for i in range(100):
                q=(t-g)*70-i
                if q<0:break
                x,y=117+i%10*94,520+i//10*72;on=u>.3+i*.25
                if i<4 and on:truck(c,x,y,.72*(1+.12*math.sin(t*8+i)),'#c8302f',INK,'#ffe14a')
                elif i==4 and on:truck(c,x,y,.72,'#fff3d6','#7a3d1c','#ffe14a',.9)
                else:truck(c,x,y,.66,'#f8cf6a','#a65a25',None,.55 if u>0 else 1)
            T(c,'Cần 15,56',70,1278,50,'#ffffff','l',o=INK,ow=13);T(c,'Có tại chỗ 0,69',1010,1278,50,'#ffe14a','r',o=INK,ow=13) if u>0 else 0
            src(c,'triệu m³, 64 dự án TP.HCM năm 2026. Nguồn: Sở NN&MT, 4/2026',1340)
    elif id=='vi':
        head(c,t,'ĐỘNG CƠ GÂY ÁN','THIẾU HÀNG');
        for i in range(4):truck(c,(t*420+i*330)%1500-200,826,1.7,['#f7c21b','#c8302f','#ffffff','#f08a3c'][i],INK,'#b4b0bd' if i%2 else '#f2c14e')
        a=.5+.15*math.sin(t*2);L(c,[(600,850),(600,470)],INK,18);L(c,[(600,850),(600,470)],'#f7c21b',8);L(c,[(440,500),(800,500)],INK,16);L(c,[(440,500),(800,500)],'#f7c21b',7);hx=700+70*math.sin(t*2);L(c,[(hx,505),(hx,600)],INK,5);R(c,hx-45,600,90,34,0,'#c8302f',INK,6)
        u=ease((t-p[1][0]+.1)/.4)
        if u>0:
            for k in(-1,1):
                x=540+k*(520-260*u)-260;R(c,x,1060,520,250,0,None,INK,14)
                for i in range(7):L(c,[(x+20+i*80,1060),(x+20+i*80,1310)],INK,10)
            s=back((t-p[1][0]-1.1)/.3)
            if s>0:
                c.save();c.translate(540,1170);c.rotate(-.05);c.scale(s,s);R(c,-330,-70,660,150,12,'#ffffff',INK,10);T(c,'CHỜ GIẤY PHÉP',0,30,76,'#c8302f');c.restore()
        src(c,'Nguồn: VOH, 15/12/2026')
    elif id=='meo':
        T(c,'SẮP XÂY NHÀ?',540,200,64,o=INK,ow=16);T(c,'NHỚ 3 VIỆC',540,320,112,'#ffe14a',o=INK,ow=22)
        it=[('Hỏi rõ giá','Gồm vận chuyển, thuế chưa?'),('Chốt cát, đá bằng giấy','Ghi luôn ngày giao'),('Đừng ôm thép','Giá đang đứng yên')]
        for i,(a,b) in enumerate(it):
            u=ease((t-p[i+1][0]+.1)/.3);y=590+i*250
            R(c,120,y-70,130,130,26,'#ffffff',INK,9)
            if u>0:
                T(c,a,290+60*(1-u),y,56,INK,'l',a=u);T(c,b,290+60*(1-u),y+60,42,'#6a5a66','l',False,a=u)
                q=cl((t-p[i+1][0]-.5)/.25)
                if q>0:
                    m=[(145,y-5),(180,y+35),(238,y-75)];
                    if q<.4:L(c,[m[0],(m[0][0]+35*q/.4,m[0][1]+40*q/.4)],'#1f8f4e',24)
                    else:r=(q-.4)/.6;L(c,[m[0],m[1],(m[1][0]+58*r,m[1][1]-110*r)],'#1f8f4e',24)
            if i<2:L(c,[(130,y+122),(930,y+122)],'#e2d3b4',5)
        host(c,540,1760,.72,T0,amp,False)
    if id in('thep','ximang','da','cat','vi'):host(c,540,1790,.66,T0,amp,False)
    if id=='cta':
        T(c,'KHAI BÁO ĐI!',540,250,118,'#ffe14a',o=INK,ow=24);k=back(t/.35);c.save();c.translate(540,560);c.scale(k,k)
        R(c,-470,-220,940,420,60,'#ffffff',INK,11);P(c,[(-40,192),(60,192),(-20,290)],'#ffffff',INK,11);R(c,-60,160,150,36,0,'#ffffff')
        for i,nm in enumerate(('Thép','Xi măng','Đá','Cát')):
            x=-345+i*230;y=-40-abs(math.sin(t*5+i))*18
            if i==0:steel(c,x,y,.36,t,'calm')
            elif i==1:bag(c,x,y,.5,t,'sly')
            elif i==2:stone(c,x,y,.52,t,'mad')
            else:
                c.new_path();c.move_to(x-95,y+85);c.curve_to(x-50,y-20,x-25,y-80,x,y-82);c.curve_to(x+25,y-80,x+50,y-20,x+95,y+85);c.close_path();fs(c,'#f2c14e',INK,7);face(c,x,y+20,.65,'scare',t)
            T(c,nm,x,150,44,INK)
        c.restore();host(c,540,1150,1.25,T0,amp)
        T(c,'Giọng đọc AI. Giá tham khảo, đổi theo ngày và nơi bán.',540,1640,30,b=False,o=INK,ow=7)
def frame(c,f):
    T0=f/30;s=next((s for s in TL if s['start']<=T0<s['end']),TL[-1]);t=T0-s['start'];p=[(a-s['start'],b-s['start']) for a,b,_ in s['p']]
    sh=0
    if s['id'] in('thep','ximang','da') and len(p)>3:
        q=t-p[3][0]-(.1 if s['id']=='thep' else .15 if s['id']=='da' else 0);sh=14*math.exp(-q*9)*math.sin(q*70) if q>.14 else 0
    c.save();c.translate(sh,sh*.6);c.set_source_surface(bg(s['id']));c.paint();scene(c,s['id'],t,p,AMP[min(f,n-1)],T0);c.restore();caption(c,T0)
    # băng hiện trường quét qua
    d=min(((T0-q['start']) for q in TL[1:]),key=abs)
    if abs(d)<.2:
        x=-1500+(d+.2)/.4*3000;c.save();c.translate(540+x,960);c.rotate(-.5);R(c,-620,-1700,1240,3400,0,'#f7c21b',INK,20)
        for y in(-1500,-1100,-700,-300,100,500,900,1300):
            for k in range(-5,6):P(c,[(k*130,y),(k*130+65,y),(k*130+5,y+110),(k*130-60,y+110)],INK)
        c.restore()
if __name__=='__main__':
    if sys.argv[1]=='s':
        for x in sys.argv[2:]:
            s=C.ImageSurface(C.FORMAT_RGB24,W,H);frame(C.Context(s),int(float(x)*30));s.write_to_png(f'f{x}.png')
    else:
        a,b,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
        e=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgra -s {W}x{H} -r 30 -i - -c:v libx264 -crf 19 -preset veryfast -pix_fmt yuv420p -threads 1 {o}.tmp.mp4',shell=True,stdin=subprocess.PIPE)
        s=C.ImageSurface(C.FORMAT_RGB24,W,H)
        for f in range(a,b):c=C.Context(s);frame(c,f);s.flush();e.stdin.write(bytes(s.get_data()))
        e.stdin.close()
        if e.wait()==0:os.rename(o+'.tmp.mp4',o+'.mp4')
