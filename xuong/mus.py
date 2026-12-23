import numpy as np,json,soundfile as sf
sr=44100;TL=json.load(open('tl.json'));N=int(TL[-1]['end']*sr);m=np.zeros(N+sr*3);fx=np.zeros(N+sr*3);rng=np.random.default_rng(1)
def add(b,t,x,g):
    i=int(t*sr)
    if 0<=i<N:b[i:i+len(x)]+=x[:len(b)-i]*g
def pl(f,d=.35):
    t=np.arange(int(d*sr))/sr;return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(7+4*k))/k for k in(1,2,3,4))*np.minimum(1,t*400)
def nz(d,k):t=np.arange(int(d*sr))/sr;return rng.standard_normal(len(t))*np.exp(-t*k)
def sw(a,b,d):t=np.arange(int(d*sr))/sr;f=a*(b/a)**(t/d);return np.sin(2*np.pi*np.cumsum(f)/sr)*np.sin(np.pi*t/d)
h=lambda n:440*2**((n-69)/12)
bt=60/112;bass=[45,52,48,52,43,50,47,50,41,48,45,48,40,47,44,47];mel=[69,None,72,71,None,69,68,None,67,None,71,69,None,67,66,None,65,None,69,67,None,65,64,None,64,68,71,None,76,None,71,68]
i=0
while i*bt/2<N/sr-.8:
    t=i*bt/2
    if i%2==0:add(m,t,pl(h(bass[(i//2)%16]),.5),.5)
    n=mel[i%32]
    if n:add(m,t,pl(h(n),.3),.2)
    if i%4==2:add(m,t,nz(.06,70),.12)
    elif i%2:add(m,t,nz(.03,140),.05)
    i+=1
thud=lambda:np.sin(2*np.pi*np.cumsum(np.linspace(150,45,int(.35*sr)))/sr)*np.exp(-np.arange(int(.35*sr))/sr*12)+.5*nz(.35,35)
S={s['id']:s for s in TL}
for s in TL[1:]:
    x=nz(.4,3);x=np.convolve(x,np.ones(12)/12,'same')*np.sin(np.pi*np.linspace(0,1,len(x)));add(fx,s['start']-.2,x,1.1)
for k,d in(('thep',.2),('ximang',.1),('da',.25)):add(fx,S[k]['p'][3][0]+d-.04,thud(),.9)
a,b,_=S['ximang']['p'][1]
for j,q in enumerate((.5,.66,.86)):add(fx,a+(b-a)*q,sw(350+j*110,800+j*180,.2),.28)
a,b,_=S['da']['p'][1];add(fx,a+(b-a)*.62,sw(180,1500,.6),.25);add(fx,a+(b-a)*.62,nz(.7,4),.25)
add(fx,S['da']['p'][2][0]+.6,(lambda t:(np.sin(2*np.pi*370*t)+np.sin(2*np.pi*466*t))*(t<.28))(np.arange(int(.3*sr))/sr),.1)
add(fx,S['cat']['p'][0][0]+.75,sw(600,180,.6),.22)
a=S['cat']['p'][2][0]
for j in range(4):add(fx,a+.3+j*.25,pl(h(76+j*2),.2),.4)
add(fx,S['vi']['p'][1][0]+.15,thud(),.5);add(fx,S['vi']['p'][1][0]+1.15,thud(),.6)
for j in(1,2,3):add(fx,S['meo']['p'][j][0]+.55,pl(h(84),.4),.4)
add(fx,0.05,sw(1400,300,.5),.2);add(fx,S['hook']['p'][1][0]-.1,thud(),.6)
f=int(1.0*sr);m[N-f:N]*=np.linspace(1,0,f);sf.write('mus.wav',m[:N]*.5,sr);sf.write('fx.wav',fx[:N]*.6,sr)
