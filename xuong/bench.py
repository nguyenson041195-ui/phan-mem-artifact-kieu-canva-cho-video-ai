import sherpa_onnx as S,numpy as np,glob,re,difflib
A='sherpa-onnx-zipformer-vi-int8-2025-04-20/'
R=S.OfflineRecognizer.from_transducer(encoder=A+'encoder-epoch-12-avg-8.int8.onnx',decoder=A+'decoder-epoch-12-avg-8.onnx',joiner=A+'joiner-epoch-12-avg-8.int8.onnx',tokens=A+'tokens.txt',num_threads=2)
def asr(x,sr):
    s=R.create_stream();s.accept_waveform(sr,x);R.decode_stream(s);return s.result.text.lower()
def pitch(x,sr):
    f=[]
    for i in range(0,len(x)-2048,2048):
        w=x[i:i+2048]
        if abs(w).max()<.05:continue
        w=w-w.mean();a=np.correlate(w,w,'full')[2047:];lo,hi=int(sr/350),int(sr/70);k=lo+a[lo:hi].argmax()
        if a[k]>.5*a[0]:f.append(sr/k)
    return np.median(f) if f else 0
L=['Mua năm khối rưỡi cát, coi chừng chỉ nhận bốn khối tám!','Đo lòng thùng xe: dài bốn mét, rộng hai mét, cát cao sáu tấc.','Nhớ ba bước: san phẳng mặt cát, đo bên trong thùng, và đo trước khi đổ.']
n=lambda t:re.sub(r'[^\w ]','',t.lower()).split()
if __name__=='__main__':
    sup='sherpa-onnx-supertonic-3-tts-int8-2026-05-11/'
    T=S.OfflineTts(S.OfflineTtsConfig(model=S.OfflineTtsModelConfig(num_threads=2,supertonic=S.OfflineTtsSupertonicModelConfig(duration_predictor=sup+'duration_predictor.int8.onnx',text_encoder=sup+'text_encoder.int8.onnx',vector_estimator=sup+'vector_estimator.int8.onnx',vocoder=sup+'vocoder.int8.onnx',tts_json=sup+'tts.json',unicode_indexer=sup+'unicode_indexer.bin',voice_style=sup+'voice.bin'))))
    def run(name,f):
        sc=[];ps=[];tx=[]
        for l in L:
            a=f(l);x=np.array(a.samples,dtype=np.float32);h=asr(x,a.sample_rate);tx.append(h);sc.append(difflib.SequenceMatcher(None,n(l),n(h)).ratio());ps.append(pitch(x,a.sample_rate))
        print(name,round(np.mean(sc),2),'F0',int(np.median(ps)),tx[0][:60],'|',tx[1][:70],flush=True)
    for s in range(10):
        def f(l,s=s):
            g=S.GenerationConfig();g.sid=s;g.num_steps=12;g.speed=1.1;g.extra['lang']='vi';return T.generate(l,g)
        run(f'super{s}',f)
    for d in glob.glob('vits-piper-vi_VN-*/'):
        m=glob.glob(d+'*.onnx')[0]
        V=S.OfflineTts(S.OfflineTtsConfig(model=S.OfflineTtsModelConfig(num_threads=2,vits=S.OfflineTtsVitsModelConfig(model=m,tokens=d+'tokens.txt',data_dir=d+'espeak-ng-data'))))
        for s in range(min(V.num_speakers,20)):run(d[17:24]+str(s),lambda l:V.generate(l,sid=s,speed=1.05))
