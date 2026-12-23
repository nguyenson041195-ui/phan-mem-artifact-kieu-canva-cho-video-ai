import json,subprocess,sys
film,cols=sys.argv[1],int(sys.argv[2]);TL={s['id']:s for s in json.load(open('tl.json'))};X=[]
for a in sys.argv[3:]:
    s,i,q=a.split(':');p=TL[s]['p'][int(i)];X.append(str(round(p[0]+(p[1]-p[0])*float(q),2)))
subprocess.run([sys.executable,film,'s']+X,check=True);n=len(X);a=['ffmpeg','-v','error','-y']
for x in X:a+=['-i',f'f{x}.png']
a+=['-filter_complex',''.join(f'[{i}]scale=360:-1[a{i}];' for i in range(n))+''.join(f'[a{i}]' for i in range(n))+f'xstack=inputs={n}:fill=black:layout='+'|'.join(f'{i%cols*360}_{i//cols*640}' for i in range(n)),'-frames:v','1','sheet.png'];subprocess.run(a,check=True)
