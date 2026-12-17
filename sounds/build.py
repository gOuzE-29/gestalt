import base64, glob, json, os
d = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(d, "src.html"), encoding="utf-8").read()
S = {os.path.basename(f)[:-4]: base64.b64encode(open(f, "rb").read()).decode() for f in sorted(glob.glob(os.path.join(d, "s", "*.mp3")))}
T = json.load(open(os.path.join(d, "tune.json")))
# tune.json: measured offset (semitones) of each sample vs its label -> real pitch = label + offset
blk = "<script>window.SAMPLES=" + json.dumps(S) + ";window.TUNE=" + json.dumps(T) + ";</script>\n"
marker = '<script>\n"use strict";'
assert src.count(marker) == 1
open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(src.replace(marker, blk + marker))
print(len(S), "samples", os.path.getsize(os.path.join(d, "index.html")) // 1024, "KB")
