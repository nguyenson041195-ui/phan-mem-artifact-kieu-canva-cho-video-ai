src=open('../mus.py').read().split("S={s['id']")[0].replace('bt=60/112','bt=60/118').replace('bass=[45,52,48,52,43,50,47,50,41,48,45,48,40,47,44,47]','bass=[38,45,41,45,38,45,41,45,43,50,46,50,45,49,52,49]').replace('mel=[69,None,72,71,None,69,68,None,67,None,71,69,None,67,66,None,65,None,69,67,None,65,64,None,64,68,71,None,76,None,71,68]','mel=[62,None,65,69,None,68,69,None,62,None,65,69,None,74,72,None,67,None,70,74,None,73,74,None,69,73,None,76,None,73,69,None]')
exec(src)
S={s['id']:s for s in TL};P=lambda i,j:S[i]['p'][j]
for s in TL[1:]:
    x=nz(.4,3);x=np.convolve(x,np.ones(12)/12,'same')*np.sin(np.pi*np.linspace(0,1,len(x)));add(fx,s['start']-.2,x,1.0)
for d in(.5,.8,1.1):add(fx,d,thud(),.6)
for j in range(3):add(fx,P('ba',j)[0]-.1,sw(700,220,.4),.25);add(fx,P('ba',j)[1]-.2,pl(h(79+j*3),.4),.45)
f=int(1.0*sr);m[N-f:N]*=np.linspace(1,0,f);sf.write('mus.wav',m[:N]*.5,sr);sf.write('fx.wav',fx[:N]*.6,sr)
