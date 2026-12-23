import film as F,film2 as G,math,sys,os,random,subprocess,cairocffi as C
from film import *
from film2 import flat,ttl,heap,tape
def er(c):
    c.set_source_rgba(*rgb('#bfe6e3'));c.paint()
    for i in range(0,W,108):R(c,i,0,4,1330,0,'#ffffff',a=.7)
    for i in range(0,1330,108):R(c,0,i,W,4,0,'#ffffff',a=.7)
    R(c,0,1330,W,600,0,'#2c7d7a');R(c,0,1330,W,14,0,INK,a=.5)
def night2(c):
    g=C.LinearGradient(0,0,0,H);g.add_color_stop_rgba(0,*rgb('#10143a'));g.add_color_stop_rgba(.7,*rgb('#3b3f86'));c.set_source(g);c.paint()
    for x,w,h in((-30,230,520),(230,190,380),(700,170,430),(880,240,600)):R(c,x,1330-h,w,h,0,'#1a1e4c');[R(c,x+26+i%3*58,1330-h+40+i//3*90,30,40,0,'#ffd36b',a=.75) for i in range(9) if (i*7+x)%3]
    R(c,0,1330,W,600,0,'#22243f');R(c,0,1330,W,14,0,INK)
def store(c):
    c.set_source_rgba(*rgb('#f0c46c'));c.paint();R(c,0,0,130,1330,0,'#b9653a',INK,9)
    for i in range(16):
        R(c,0,i*86,124,5,0,'#8d4726')
    R(c,0,1330,W,600,0,'#6d4a34');R(c,0,1330,W,14,0,INK)
F.BG.update(hook=night2,ba=er,cta=F.ctabg)
def lump(c,x,y,r,f='#a9a4ae'):
    P(c,[(x-r,y+r*.3),(x-r*.7,y-r*.7),(x+r*.1,y-r),(x+r*.9,y-r*.4),(x+r,y+r*.5),(x+r*.2,y+r*.9),(x-r*.6,y+r*.8)],f,INK,6)
def drop(c,x,y,s,t,ph=0):
    c.save();c.translate(x,y+math.sin(t*6+ph)*10);c.scale(s,s);c.new_path();c.move_to(0,-120);c.curve_to(30,-60,85,-10,80,45);c.curve_to(75,105,-75,105,-80,45);c.curve_to(-85,-10,-30,-60,0,-120);c.close_path();fs(c,'#58c4ee',INK,9)
    R(c,-84,0,168,46,10,INK);[(O(c,k*34,22,17,'#ffffff'),O(c,k*34+5,24,8,INK)) for k in(-1,1)];L(c,[(-22,68),(6,78),(28,62)],INK,8);[L(c,[(k*30,92),(k*(38+8*math.sin(t*12+ph)),124)],INK,11) for k in(-1,1)]
    L(c,[(78,12),(120,-12)],INK,14);L(c,[(78,22),(122,30)],INK,14);c.restore()
def house(c,x,y,s,cr=0):
    c.save();c.translate(x,y);c.scale(s,s);R(c,-190,130,380,46,0,'#8f96a3',INK,8)
    for k in(-150,110):R(c,k,-60,40,190,0,'#b9bfca',INK,8)
    R(c,-190,-104,380,46,0,'#a3aab7',INK,8);P(c,[(-220,-104),(0,-230),(220,-104)],'#d9342b',INK,9);c.restore()
def monitor(c,x,y,w,h,t,flat_):
    R(c,x,y,w,h,22,'#14242c',INK,10);pts=[]
    for i in range(0,w-50,6):
        u=((i/(w-50))*3-t*1.3)%1;v=0
        if not flat_:v=-70 if .42<u<.46 else 45 if .46<=u<.5 else -14 if .6<u<.68 else 0
        elif .44<u<.5:v=-16
        pts.append((x+25+i,y+h/2+v*h/200))
    L(c,pts,'#ff6b5a' if flat_ else '#7dffb0',8)

def check(c,x,y,k):
    c.save();c.translate(x,y);c.scale(k,k);O(c,0,0,50,'#1f8f4e',INK,8);L(c,[(-24,2),(-6,22),(26,-18)],'#ffffff',13);c.restore()
def scene3(c,id,t,p,amp,T0):
    if id=='hook':
        ttl(c,t+.04,'CHỌN VẬT LIỆU','KHỎI HỐI HẬN?',96)
        u=ease(t/.7);house(c,540,960+(1-u)*500,1.45)
        k1=back((t-.5)/.35);k2=back((t-.8)/.35);k3=back((t-1.1)/.35)
        if k1>0:c.save();c.translate(210,1180);c.scale(k1,k1);steel(c,0,0,.7,t,'sly');c.restore()
        if k2>0:c.save();c.translate(870,1150);c.scale(k2,k2);bag(c,0,0,.75,t,'scare',math.sin(t*6)*.05);c.restore()
        if k3>0:c.save();c.translate(540,1250);c.scale(k3,k3);stone(c,0,0,.6,t,'calm');c.restore()
        T(c,'?',540,720+math.sin(t*5)*10,150,'#ffe14a',o=INK,ow=20)
    elif id=='ba':
        T(c,'3 ĐIỀU PHẢI NHỚ',540,300,96,'#ffe14a',o=INK,ow=22)
        rows=[('NGÀY SẢN XUẤT','Hàng mới, còn hạn dùng'),('DẤU HỢP QUY','Có giấy chứng nhận đi kèm'),('MUA ĐỦ DÙNG','Đừng ôm hàng trữ lâu')]
        for i,(a,b) in enumerate(rows):
            s=p[i][0]-.1;u=ease((t-s)/.4);y=560+i*270
            if u<=0:continue
            x0=80+(1-u)*1100;R(c,x0,y-115,920,230,34,'#ffffff',INK,10)
            O(c,x0+80,y-70,38,'#c8302f',INK,7);T(c,str(i+1),x0+80,y-52,52)
            cx=x0+200
            if i==0:R(c,cx-70,y-80,140,170,20,'#e8d9bf',INK,7);R(c,cx-70,y-40,140,40,0,'#2e6fb5',INK,6);T(c,'NSX',cx,y+60,38,'#c8302f')
            elif i==1:O(c,cx,y,78,'#ffe14a',INK,8);T(c,'CR',cx,y+22,62,INK)
            else:
                for j in range(3):R(c,cx-80+j*8,y+40-j*48,150,44,16,'#e8d9bf' if j%2 else '#dccaa8',INK,6)
            T(c,a,x0+590,y-8,58,INK,b=True);T(c,b,x0+590,y+52,34,'#4a4f57',b=False)
            k=back((t-p[i][1]+.2)/.3)
            if k>0:check(c,x0+880,y-110,k)
        src(c,'Nội dung tham khảo chung. Công trình cụ thể hỏi kỹ sư.',1352)
    elif id=='cta':
        T(c,'BẠN ĐANG CHỌN',540,230,92,'#ffe14a',o=INK,ow=22);T(c,'VẬT LIỆU GÌ?',540,350,104,'#ffffff',o=INK,ow=22)
        steel(c,250,720,.6,t,'calm');bag(c,540,690,.75,t,'sly',math.sin(t*4)*.06);stone(c,830,730,.55,t,'calm')
        host(c,540,1150,1.2,T0,amp);T(c,'Giọng đọc AI. Công trình cụ thể, hỏi kỹ sư giám sát.',540,1650,30,b=False,o=INK,ow=7)
    if id!='cta':host(c,540,1790,.66,T0,amp,False)
F.scene=scene3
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
