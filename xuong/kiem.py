"""Kiểm video: ../ve/bin/python ../kiem.py Tap4.mp4  (chạy trong thư mục tập, sau mk.sh)"""
import sys,os,json,subprocess,difflib,re
ROOT=os.path.dirname(os.path.abspath(__file__));D=os.getcwd();sys.path.insert(0,ROOT);os.chdir(ROOT)
from bench import asr,n
os.chdir(D);import soundfile as sf
v=sys.argv[1];J=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration,size:stream=width,height,codec_name','-of','json',v]))
d=float(J['format']['duration']);vs=next(s for s in J['streams'] if 'width' in s);bad=0
def ck(ok,t):
    global bad;bad+=not ok;print('ĐẠT ' if ok else 'LỖI ',t)
ck(d>=60,f'dài {d:.1f} giây (cần từ 60)');ck((vs['width'],vs['height'])==(1080,1920),f"khung {vs['width']}x{vs['height']}");ck(any(s['codec_name']=='aac' for s in J['streams']),'có tiếng')
e=subprocess.run(['ffmpeg','-hide_banner','-i',v,'-af','loudnorm=print_format=json','-vn','-f','null','-'],capture_output=True,text=True).stderr
lu=float(re.search(r'"input_i" : "([-\d.]+)"',e)[1]);ck(-16<=lu<=-12,f'độ lớn {lu} LUFS (đích -14)')
x,sr=sf.read('mix.wav',dtype='float32');S=json.load(open('script.json'));TL=json.load(open('tl.json'))
for a,b in zip(S,TL):
    for l,p in zip(a['l'],b['p']):
        h=asr(x[max(0,int((p[0]-.1)*sr)):int((p[1]+.15)*sr)],sr);q=difflib.SequenceMatcher(None,n(l[0]),n(h)).ratio()
        if q<.85:print(f"NGHE LẠI {p[0]:.1f}s ({q:.2f}) lời: {l[0]} | máy nghe: {h}")
print('Số lỗi:',bad);sys.exit(bad>0)
