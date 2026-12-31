"""dif.py a.mp4 b.mp4 : onde dois videos do mesmo tamanho ficam diferentes (4 quadros por segundo, 108x192)."""
import subprocess,sys,numpy as np
def le(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-vf','fps=4,scale=108:192','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout,np.uint8).reshape(-1,192,108).astype(float)
a,b=le(sys.argv[1]),le(sys.argv[2]); n=min(len(a),len(b)); d=np.abs(a[:n]-b[:n]); q=(d>12).mean((1,2))*100
print(n,'quadros; diferentes (seg, % da tela):',[(round(i/4,2),round(float(v),1)) for i,v in enumerate(q) if v>.6])
