import sys,os;ROOT=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,ROOT);D=os.getcwd();os.chdir(ROOT)
import sherpa_onnx as S,numpy as np,json,soundfile as sf
from bench import asr,n
import difflib
p='sherpa-onnx-supertonic-3-tts-int8-2026-05-11/'
T=S.OfflineTts(S.OfflineTtsConfig(model=S.OfflineTtsModelConfig(num_threads=2,supertonic=S.OfflineTtsSupertonicModelConfig(duration_predictor=p+'duration_predictor.int8.onnx',text_encoder=p+'text_encoder.int8.onnx',vector_estimator=p+'vector_estimator.int8.onnx',vocoder=p+'vocoder.int8.onnx',tts_json=p+'tts.json',unicode_indexer=p+'unicode_indexer.bin',voice_style=p+'voice.bin'))))
os.chdir(D);sr=T.sample_rate;out=[];aud=[];t=0
def z(d):
    global t
    k=int(d*sr);aud.append(np.zeros(k));t+=k/sr
for s in json.load(open('script.json')):
    sc={'id':s['id'],'start':t,'p':[]};z(.1 if s['id']=='hook' else .22)
    for say,cap,gap in s['l']:
        best=None
        for k in range(4):
            g=S.GenerationConfig();g.sid=8;g.num_steps=16;g.speed=float(os.environ.get("SP","1.04"));g.extra['lang']='vi';a=T.generate(say,g);x=np.array(a.samples,dtype=np.float32);h=asr(x,sr);q=difflib.SequenceMatcher(None,n(say),n(h)).ratio()
            if not best or q>best[0]:best=(q,x,h)
            if q==1:break
        q,x,h=best;print(round(q,2),h,file=sys.stderr)
        i=np.where(abs(x)>.012)[0];x=x[max(0,i[0]-400):i[-1]+1800];x=x/np.sqrt(np.mean(x**2))*.11
        sc['p'].append([t,t+len(x)/sr,cap]);aud.append(x);t+=len(x)/sr;z(gap)
    z(s.get('tail',.2));sc['end']=t;out.append(sc)
sf.write('voice.wav',np.clip(np.concatenate(aud),-1,1),sr);json.dump(out,open('tl.json','w'),ensure_ascii=False)
for s in out:print(s['id'],round(s['start'],2),round(s['end'],2),[(round(a-s['start'],1),round(b-s['start'],1)) for a,b,_ in s['p']],file=sys.stderr)
