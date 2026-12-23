src=open('../mus.py').read().split("S={s['id']")[0].replace('bt=60/112','bt=60/116')
exec(src)
S={s['id']:s for s in TL};P=lambda i,j:S[i]['p'][j]
for s in TL[1:]:
    x=nz(.4,3);x=np.convolve(x,np.ones(12)/12,'same')*np.sin(np.pi*np.linspace(0,1,len(x)));add(fx,s['start']-.2,x,1.1)
add(fx,0.05,sw(1400,300,.5),.2);add(fx,P('hook',0)[0]+1.6,thud(),.6);add(fx,P('hook',1)[0],sw(500,1200,.4),.2)
for k,d in(('thep',.1),('ximang',0)):add(fx,P(k,3)[0]+d,thud(),.9)
for j in range(3):add(fx,P('thep',2)[0]+j/1.6,pl(h(79+j*3),.3),.35)
a=P('ximang',2)[0]
for j in range(12):add(fx,a+.4+2.6*(1-(1-j/12)**.5),pl(h(86),.06),.2)
add(fx,P('cat',1)[0]+1.1,sw(600,180,.4),.22);add(fx,P('cat',2)[0]+.3,thud(),.5);add(fx,P('cat',3)[0],pl(h(84),.4),.4);add(fx,P('cat',4)[0],thud(),1)
for j in(1,2,3):add(fx,P('meo',j)[0]+.55,pl(h(84),.4),.4)
f=int(1.0*sr);m[N-f:N]*=np.linspace(1,0,f);sf.write('mus.wav',m[:N]*.5,sr);sf.write('fx.wav',fx[:N]*.6,sr)
