"""Render a GLES 3 desert fragment shader with a headless EGL pbuffer."""
from ctypes import *
from pathlib import Path
from PIL import Image
import argparse,time,os,json,math,statistics
base=Path(__file__).resolve().parent
p=argparse.ArgumentParser()
p.add_argument('out')
p.add_argument('--size',type=int,default=512)
p.add_argument('--height',type=int)
p.add_argument('--span',type=float,default=2.21)
p.add_argument('--cx',type=float,default=0.)
p.add_argument('--cy',type=float,default=0.)
p.add_argument('--seed',type=int,default=1947)
p.add_argument('--angle',type=float,default=0.)
p.add_argument('--benchmark-repeats',type=int,default=1)
p.add_argument('--detail',type=int,choices=[0,1,2],default=2)
p.add_argument('--field',action='store_true')
p.add_argument('--style',nargs=4,type=float,default=[1.0,0.72,1.0,1.0])
p.add_argument('--shader',default=str(base/'desert.frag'))
p.add_argument('--grade',nargs=4,type=float,default=[0.0,0.0,0.0,0.0])
a=p.parse_args()
os.environ.setdefault('EGL_PLATFORM','surfaceless')
E=CDLL('libEGL.so.1');G=CDLL('libGLESv2.so.2')
I=c_int; U=c_uint; P=c_void_p; F=c_float
def sig(d,n,out,*arg):
 fn=getattr(d,n);fn.restype=out;fn.argtypes=arg;return fn
def ok(v,n):
 if not v:raise RuntimeError(n)
 return v
D=sig(E,'eglGetDisplay',P,P)(None)
maj=I();minr=I();ok(sig(E,'eglInitialize',U,P,POINTER(I),POINTER(I))(D,byref(maj),byref(minr)),'eglInitialize')
ok(sig(E,'eglBindAPI',U,U)(0x30a0),'eglBindAPI')
atts=(I*11)(0x3033,1,0x3040,0x40,0x3024,8,0x3023,8,0x3022,8,0x3038)
cfg=P(); nn=I()
ok(sig(E,'eglChooseConfig',U,P,POINTER(I),POINTER(P),I,POINTER(I))(D,atts,byref(cfg),1,byref(nn)) and nn.value,'eglChooseConfig')
# Explicitly choose an 8-bit alpha color buffer; no default XRGB surface.
atts=(I*13)(0x3033,1,0x3040,0x40,0x3024,8,0x3023,8,0x3022,8,0x3021,8,0x3038)
ok(sig(E,'eglChooseConfig',U,P,POINTER(I),POINTER(P),I,POINTER(I))(D,atts,byref(cfg),1,byref(nn)) and nn.value,'eglChooseConfig alpha')
W,H=a.size,a.height or a.size
surf=ok(sig(E,'eglCreatePbufferSurface',P,P,P,POINTER(I))(D,cfg,(I*5)(0x3057,W,0x3056,H,0x3038)),'eglCreatePbufferSurface')
ctx=ok(sig(E,'eglCreateContext',P,P,P,P,POINTER(I))(D,cfg,None,(I*3)(0x3098,3,0x3038)),'eglCreateContext')
ok(sig(E,'eglMakeCurrent',U,P,P,P,P)(D,surf,surf,ctx),'eglMakeCurrent')
meta={k:sig(G,'glGetString',c_char_p,U)(n).decode() for k,n in [('renderer',0x1f01),('version',0x1f02)]}
def shader(mode,src):
 k=sig(G,'glCreateShader',U,U)(mode)
 c=c_char_p(src.encode())
 sig(G,'glShaderSource',None,U,I,POINTER(c_char_p),POINTER(I))(k,1,byref(c),None)
 sig(G,'glCompileShader',None,U)(k)
 b=I();sig(G,'glGetShaderiv',None,U,U,POINTER(I))(k,0x8b81,byref(b))
 if not b.value:
  log=create_string_buffer(10000);sig(G,'glGetShaderInfoLog',None,U,I,POINTER(I),P)(k,len(log),None,log)
  raise RuntimeError(log.value.decode())
 return k
vs=shader(0x8b31,'#version 300 es\nvoid main(){ vec2 p=vec2(gl_VertexID==1?3.0:-1.0,gl_VertexID==2?3.0:-1.0);gl_Position=vec4(p,0.0,1.0); }')
fs=shader(0x8b30,Path(a.shader).read_text())
pr=sig(G,'glCreateProgram',U)()
att=sig(G,'glAttachShader',None,U,U);att(pr,vs);att(pr,fs)
sig(G,'glLinkProgram',None,U)(pr)
nr=I();sig(G,'glGetProgramiv',None,U,U,POINTER(I))(pr,0x8b82,byref(nr))
if not nr.value:
 log=create_string_buffer(10000);sig(G,'glGetProgramInfoLog',None,U,I,POINTER(I),P)(pr,len(log),None,log);raise RuntimeError(log.value.decode())
sig(G,'glUseProgram',None,U)(pr)
location=lambda n:sig(G,'glGetUniformLocation',I,U,c_char_p)(pr,n.encode())
seti=lambda n,v:sig(G,'glUniform1i',None,I,I)(location(n),v)
def setf(n,*v):sig(G,f'glUniform{len(v)}f',None,I,*([F]*len(v)))(location(n),*v)
setf('uResolution',W,H);setf('uCenter',a.cx,a.cy);setf('uSpan',a.span);setf('uAngle',math.radians(a.angle));setf('uStyle',*a.style);setf('uGrade',*a.grade)
seti('uSeed',a.seed);seti('uHex',int(not a.field));seti('uDetail',a.detail)
sig(G,'glViewport',None,I,I,I,I)(0,0,W,H)
draw=sig(G,'glDrawArrays',None,U,I,I);finish=sig(G,'glFinish',None)
if a.benchmark_repeats>1:
 for _ in range(2):draw(4,0,3);finish()
ts=[]
for _ in range(max(1,a.benchmark_repeats)):
 start=time.perf_counter()
 draw(4,0,3);finish()
 ts.append(time.perf_counter()-start)
meta['mesa_draw_seconds']=round(statistics.median(ts),5)
meta['renders']=len(ts)
buf=(c_ubyte*(W*H*4))()
sig(G,'glReadPixels',None,I,I,I,I,U,U,P)(0,0,W,H,0x1908,0x1401,buf)
im=Image.frombytes('RGBA',(W,H),bytes(buf)).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
assert im.getpixel((W//2,H//2))[3]==255
if not a.field:assert im.getpixel((0,0))[3]==0
im.save(a.out,compress_level=6)
print(json.dumps(meta))
