import base64,glob,json,os,sys
d=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(d,'src.html'),encoding='utf-8').read()
S={os.path.basename(f)[:-4]:base64.b64encode(open(f,'rb').read()).decode() for f in sorted(glob.glob(os.path.join(d,'sounds','s','*.mp3'))) if os.path.basename(f).split('_')[0] in ('xylo','harp','salamander')}
T=json.load(open(os.path.join(d,'sounds','tune.json')))
sm=open(os.path.join(d,'vendor','smplr-1.3.0.mjs'),encoding='utf-8').read()
i=sm.rindex('export {');j=sm.index('};',i)
sm=sm[:i]+'window.smplr={'+sm[i+8:j]+'};'+sm[j+2:]
assert 'import.meta' not in sm and '\nimport ' not in sm
blk='<script>/* smplr 1.3.0, MIT, github.com/danigb/smplr */\n'+sm.replace('</script','<\\/script')+'\n</script>\n<script>window.SAMPLES='+json.dumps(S)+';window.TUNE='+json.dumps(T)+';</script>\n'
assert src.count('<script>\n"use strict";')==1
out=src.replace('<script>\n"use strict";',blk+'<script>\n"use strict";')
open(os.path.join(d,'index.html'),'w',encoding='utf-8').write(out)
print(len(S),'samples',len(out)//1024,'KB')
