import numpy as np
from PIL import Image,ImageDraw,ImageFont
from math import sqrt
import hashlib
S=512; R=242
yy,xx=np.mgrid[:S,:S].astype(np.float32); X=(xx-S/2+.5)/R; Y=(yy-S/2+.5)/R
dist=np.maximum(np.abs(X),.5*np.abs(X)+sqrt(3)*.5*np.abs(Y))-sqrt(3)/2
clip=lambda x:np.clip(x,0,1)
def smooth(a,b,x):
 t=clip((x-a)/(b-a));return t*t*(3-2*t)
mix=lambda a,b,t:a+(b-a)*t
def h(ix,iy,s):
 q=ix.astype(np.int64)*374761393+iy.astype(np.int64)*668265263+s*1442695041
 q=((q^(q>>13))*1274126177)&0xffffffff
 return ((q^(q>>16))&0xffffff)/16777215.
def n(x,y,s):
 i=np.floor(x);j=np.floor(y)
 u=smooth(0,1,x-i);v=smooth(0,1,y-j)
 return mix(mix(h(i,j,s),h(i+1,j,s),u),mix(h(i,j+1,s),h(i+1,j+1,s),u),v)
def field(x,y,s):
 return .58*n(x,y,s)+.28*n(2.03*x+6.2,2.03*y-2.1,s+7)+.14*n(4.15*x,4.15*y,s+13)
def rgb(a):return np.array(bytes.fromhex(a).hex() and list(bytes.fromhex(a)),np.float32)
def pal(t,a,b,c):
 return mix(mix(rgb(a),rgb(b),smooth(.10,.63,t)[...,None]),rgb(c),smooth(.54,.92,t)[...,None])
# Label, shadow/midtone/sun, soil/moss tint, coverage, coarse scale, grain
G=[
('Spring meadow','25381f','67844a','a2ae66','77704d',.94,2.6,.18),
('Deep pasture','223520','45673b','788d55','5d5a42',.92,3.6,.20),
('Dry meadow','3f4627','78844c','b2af6c','927749',.73,3.4,.25),
('Heather green','333f2e','65835b','9fa67b','82766b',.83,3.1,.20),
('Woodland moss','25362c','4b6e4b','83985e','574e3b',.89,4.3,.15),
('Sun-worn verge','4b542e','838e50','b2a565','a1875c',.63,3.8,.22),
('Marsh sedge','263731','506c52','82917b','4f5044',.78,3.2,.17),
('Sparse hill grass','3a472c','697e49','a2a369','907758',.54,3.3,.23)]
D=[
('Garden loam','342922','624d39','8e7354','afa28b',.13,3.7,.24),
('Packed trail','4e4133','866b4d','baa283','d0c1a3',.08,3.0,.13),
('Warm clay','57362c','95634c','bc8c6d','bcab8d',.04,2.0,.13),
('River silt','403d32','716a54','a4997c','b4a58a',.09,3.2,.13),
('Rocky soil','423c32','73634e','a18f75','bbb09c',.28,3.7,.25),
('Sandy track','645437','9b8258','c9af80','d1bd93',.14,3.0,.17),
('Damp earth','2c2924','514937','786750','95836b',.09,3.0,.19),
('Mossy earth','36382a','665b41','8d7f59','6e8050',.20,4.0,.22)]
def render(group, row, col):
 p=(G if group=='Grass' else D)[row]
 label,lo,mid,hi,accent,amount,scale,grit=p
 seed=1009+row*191+col*31+(0 if group=='Grass' else 2009)
 x=X+col*.93;y=Y+row*.49
 nx=x+.38*(n(x*2,y*2,seed+80)-.5)
 ny=y+.38*(n(x*2,y*2,seed+91)-.5)
 base=field(nx*scale,ny*scale,seed)
 med=n(x*13.0,y*13.0,seed+34)
 # Tiny details are continuous fields, never image pixels or per-hex bevels.
 fine=n(x*43.0+4,y*46.0,seed+66)
 broad=.76*base+.16*med+.08*fine
 if group=='Grass':
  meadow=pal(broad,lo,mid,hi)
  stems=n(nx*67+4*med,ny*105,seed+27)
  blade=smooth(.59,.9,stems)*smooth(.35,.71,med)
  meadow*=1+(blade[...,None]-.14)*grit
  gap=field(nx*3.8+13,ny*3.8,seed+120)
  grass=smooth(1-amount-.14,1-amount+.24,gap)
  earth=rgb(accent)[None,None,:]*(.79+.37*broad[...,None])
  color=mix(earth,meadow,grass[...,None])
 else:
  color=pal(broad,lo,mid,hi)
  cellx=nx*(12+row%3*2);celly=ny*(12+row%3*2); iu=np.floor(cellx);iv=np.floor(celly)
  u=cellx-iu;v=celly-iv
  dx=u-mix(.22,.78,h(iu,iv,seed+73));dy=v-mix(.21,.79,h(iu,iv,seed+79))
  size=mix(.065,.24,h(iu,iv,seed+81))
  radius=np.hypot(dx*.91+dy*.23,dy*1.28)
  eligible=h(iu,iv,seed+76)>(1-amount)
  stone=(1-smooth(size*.72,size,radius))*eligible
  lit=clip(.65-.42*dy/size+.22*dx/size)
  grain=(fine-.50)*grit + (med-.5)*.105
  color*=1+grain[...,None]
  color=mix(color,rgb(accent)[None,None,:]*(.60+.50*lit[...,None]),(stone*.75)[...,None])
  if row==2 or row==5:
   band=n(nx*2.1,ny*(15 if row==2 else 8),seed+177)
   color*=1+(band[...,None]-.5)*.12
  if row==7:
   moss=smooth(.49,.73,field(nx*5,ny*5,seed+159))
   color=mix(color,rgb(accent)[None,None,:]*(.76+.45*base[...,None]),(.65*moss)[...,None])
  if row==6:
   damp=smooth(.5,.79,field(nx*4,ny*4,seed+130))
   color*=1-.24*damp[...,None]
 inside=clip(.5-dist*R); edge=clip(.5-(dist+1.5/R)*R)
 # Ink outline is separate from the material.
 color=mix(np.array([24,28,27]),color,edge[...,None])
 return Image.fromarray(np.dstack([np.uint8(np.clip(color,0,255)),np.uint8(255*inside)]),'RGBA')
F='/usr/share/fonts/truetype/dejavu/DejaVuSans'
ft=lambda z,b=False:ImageFont.truetype(F+('-Bold' if b else '')+'.ttf',z)

from scipy.ndimage import gaussian_filter
import math, json, argparse
from pathlib import Path
from PIL import ImageFilter
rng=np.random.default_rng
THRESH=np.array([.2126,.7152,.0722])
MASK=dist<-.27
OUTLINE=np.uint8(255*clip(.5-dist*R))
def ribbon(painter, pts, widths, col):
 a=[];b=[]
 for i,(x,y) in enumerate(pts):
  vx,vy=pts[min(len(pts)-1,i+1)]-pts[max(0,i-1)]
  norm=max(math.hypot(vx,vy),.01); nx=-vy/norm*widths[i];ny=vx/norm*widths[i]
  a.append((x+nx,y+ny));b.append((x-nx,y-ny))
 painter.polygon(a+b[::-1],fill=col)

def perlin(x,y,seed):
 i=np.floor(x);j=np.floor(y);u=x-i;v=y-j
 # Quintic interpolation makes slopes join smoothly at lattice boundaries.
 sm=lambda z:z*z*z*(z*(6*z-15)+10)
 def dot(a,b):
  th=math.tau*h(i+a,j+b,seed)
  return np.cos(th)*(u-a)+np.sin(th)*(v-b)
 return mix(mix(dot(0,0),dot(1,0),sm(u)),mix(dot(0,1),dot(1,1),sm(u)),sm(v))

def blade_surface(d,shape,w,c,z,softened=.86):
 offs=np.diff(shape,axis=0)
 tangents=np.vstack([offs[:1],(offs[:-1]+offs[1:])*.5,offs[-1:]])
 norm=np.maximum(1e-4,np.linalg.norm(tangents,axis=1))
 normals=np.c_[-tangents[:,1]/norm,tangents[:,0]/norm]
 widths=w*np.array([.42,.88,1.,.90,.64,.31,0])
 curve_x=shape+normals*widths[:,None]
 curve_y=shape-normals*widths[:,None]
 hotspot=np.array([.72,.98,1.09,1.04,1.16,1.23])
 f=(normals[:,0]+normals[:,1])*.15
 for j in range(6):
  blend=.12+max(0,f[j])*.34
  colorL=tuple(np.uint8(np.clip(c*hotspot[j]*(1.+blend+f[j]),0,255)))
  colorR=tuple(np.uint8(np.clip(c*hotspot[j]*(1.-blend-f[j]),0,255)))
  d.polygon([tuple(shape[j]),tuple(curve_x[j]),tuple(curve_x[j+1]),tuple(shape[j+1])],fill=colorL)
  d.polygon([tuple(shape[j]),tuple(curve_y[j]),tuple(curve_y[j+1]),tuple(shape[j+1])],fill=colorR)

def meadow(seed=1073, wind=.26, clump_density=1.0, broadleaf=1.0, blooms=1.0, black=.94, gain=1.0, soft=.8, backed=True, under=1.5, bsize=1.36, spread_reach=1.03):
 r=rng(seed)
 x=X+.17*(field(X*4,Y*4,seed+5)-.5); y=Y+.17*(field(X*4,Y*4,seed+9)-.5)
 coarse=field(x*3.6,y*4.1,seed+3)
 fine=field(x*64,y*71,seed+11)
 ton=.75*coarse+.15*field(x*12,y*13,seed+14)+.10*fine
 base=pal(ton,'213009','4e681a','7b9030')
 blade_colors=np.array([[39,59,14],[62,91,19],[75,104,23],[89,109,27],[104,128,33],[130,149,49],[153,168,62],[82,110,34],[100,125,51]],float)
 clumps=[]
 attempts=550
 for _ in range(attempts):
  px,py=r.uniform(-8,S+8,2); a=math.atan2(py-S/2,px-S/2)
  if max(abs(px-S/2),.5*abs(px-S/2)+.5*sqrt(3)*abs(py-S/2))>sqrt(3)*R/2+38:continue
  i,j=int(np.clip(py,0,S-1)),int(np.clip(px,0,S-1))
  c=coarse[i,j]
  if r.random()>.34+.58*c:continue
  size=r.uniform(.56,1.33)*math.sqrt(clump_density)
  pad=r.uniform(22,38)*size/clump_density
  if any((px-u)**2+(py-v)**2<max(pad,min(w,1.0)*19)**2 for u,v,w,k in clumps):continue
  clumps.append((px,py,size,r.random()))
 canopy=Image.new('L',(S,S));dc=ImageDraw.Draw(canopy)
 midtones=Image.new('L',(S,S));dm=ImageDraw.Draw(midtones)
 for px,py,hgt,k in clumps:
  z=16*hgt
  dc.ellipse((px-z+6*hgt,py-z+9*hgt,px+z+16*hgt,py+z+12*hgt),fill=int(135*hgt))
  dm.ellipse((px-z,py-z,px+z,py+z),fill=int(125*hgt))
 shadow=np.asarray(canopy.filter(ImageFilter.GaussianBlur(8.6)),np.float32)/255.
 presence=np.asarray(midtones.filter(ImageFilter.GaussianBlur(13)),np.float32)/255.
 shoulderdark=(1-.43*shadow-.22*presence)*black
 base*=shoulderdark[...,None]
 im=Image.fromarray(np.uint8(np.clip(base,0,255)),'RGB');d=ImageDraw.Draw(im)
 strokes=[]
 # Short understory: mostly subdued, used to link the larger tufts.
 for _ in range(int(4700*under)):
  px,py=r.uniform(0,S,2);i,j=int(py),int(px)
  if dist[i,j]>.05 or r.random()>(.72 if under>1.3 else .59):continue
  a=r.uniform(0,math.tau);l=r.uniform(3.4,12.7);w=r.uniform(.41,1.02)
  dx,dy=math.cos(a),math.sin(a); b=float(coarse[i,j])
  c=blade_colors[r.integers(0,6)]*r.uniform(.66,1.0)*(.82+.25*b)
  d.polygon([(px,py),(px+dx*l*.36-dy*w,py+dy*l*.36+dx*w),(px+dx*l,py+dy*l),(px+dx*l*.64+dy*w*.6,py+dy*l*.64-dx*w*.6)],fill=tuple(np.uint8(c)))
 for px,py,hgt,k in clumps:
  # Use a small overlapping community of crown centers, not isolated evenly-spaced plants.
  col_shift=r.integers(-1,2);ax=r.uniform(0,math.tau)
  alt=(1+.28*(r.random()-.5))
  for leaflet in range(int(r.integers(25,43)*clump_density)):
   vr=r.uniform(0,2*math.pi)+ax
   rr=(r.random()**.8)*9.3*hgt
   ox,oy=px+math.cos(vr)*rr,py+math.sin(vr)*rr
   a=vr+r.normal(0,.42)
   dx,dy=math.cos(a),math.sin(a)
   physical_length=r.uniform(8,30)*hgt*spread_reach
   bodyheight=r.uniform(3,18)*hgt
   sweep=r.uniform(-.49,.49)*physical_length
   u=np.linspace(0,1,7)
   grow=u**1.20
   tipfall=u*u
   curl=sweep*(u*u-.15*u)
   hx,hy=ox+dx*physical_length*grow-dy*curl+(wind*bodyheight*u),oy+dy*physical_length*grow+dx*curl-bodyheight*(u-u*u)*1.85
   shape=np.c_[hx,hy]
   w=hgt*r.uniform(.61,1.46)
   basec=blade_colors[np.clip(r.integers(0,len(blade_colors))+col_shift,0,len(blade_colors)-1)]*alt*r.uniform(.74,1.17)*(1-.18*(dx+dy))
   z=hgt*bodyheight+r.uniform(0,6)
   strokes.append((z,shape,w,basec,bodyheight))
 for z,shape,w,basec,height in sorted(strokes,key=lambda a:a[0]):
  guess=.86+.25*min(z/18,1)
  c=basec*guess*gain
  color=lambda gg:tuple(np.uint8(np.clip(c*gg,0,255)))
  u=np.linspace(0,1,7)
  offs=np.c_[u*max(1,height*.38),u*max(1,height*.47)]
  width=[.38*w,.83*w,1.0*w,.91*w,.64*w,.34*w,.0]
  if z>6:ribbon(d,shape+offs,width,color(.46))
  blade_surface(d,shape,w,c,z)
 leaf_rng=rng(seed+72)
 for px,py,hgt,k in clumps:
  if k>.34*broadleaf:continue
  for k2 in range(2+leaf_rng.integers(1,5)):
   theta=leaf_rng.uniform(0,math.tau)
   reach=leaf_rng.uniform(5,20)*hgt
   ctr=np.array([px+math.cos(theta)*reach,py+math.sin(theta)*reach])
   d.line([(px,py),tuple(ctr+[0,1])],fill='#51672a',width=1)
   for a in [theta-.9,theta,theta+1.0]:
    dp=np.array([math.cos(a),math.sin(a)]); nrm=np.array([-dp[1],dp[0]])
    l=leaf_rng.uniform(3.8,9.7)*hgt*bsize
    u0=ctr+dp*.7
    poly=[u0,u0+dp*.2*l+nrm*.34*l,u0+dp*.60*l+nrm*.47*l,u0+dp*.92*l+nrm*.29*l,u0+dp*l,u0+dp*.86*l-nrm*.29*l,u0+dp*.48*l-nrm*.43*l,u0+dp*.2*l-nrm*.29*l]
    le=blade_colors[leaf_rng.integers(2,9)]*leaf_rng.uniform(.96,1.42)*gain
    d.polygon([tuple(q+[1.7,2.5]) for q in poly],fill='#1a2811')
    d.polygon([tuple(q) for q in poly],fill=tuple(np.uint8(np.clip(le,0,255))))
    d.polygon([tuple(poly[j]) for j in range(5)],fill=tuple(np.uint8(np.clip(le*1.17,0,255))))
    d.line([tuple(u0),tuple(u0+dp*.85*l)],fill=tuple(np.uint8(np.clip(le*1.30,0,255))),width=1)
  if k<.19*blooms:
   for j in range(3+leaf_rng.integers(2,8)):
    u,v=leaf_rng.normal(0,7.5,2)+[px+6,py-8];rad=leaf_rng.uniform(.66,1.65)*hgt
    d.line([(u+2,v+6),(u,v)],fill='#87914a',width=1)
    for a in np.arange(5)*math.tau/5:
     p=u+rad*math.cos(a);q=v+rad*math.sin(a)
     rr=rad*.68
     d.ellipse((p-rr,q-rr*.77,p+rr,q+rr*.77),fill=tuple(leaf_rng.integers([207,212,155],[245,245,224])))
    d.point((u,v),fill='#d0c15b')
 if soft: im=im.filter(ImageFilter.GaussianBlur(soft))
 im.putalpha(Image.fromarray(OUTLINE))
 return im

def trail(seed=519,b=1., mid=.30, grit=.24, shadow=.5, wear=.8, mottled=1., brightness=0., hot=.0, mask_offset=.0, blur=1.06, bump=1.0, gritpatch=0.0):
 r=rng(seed+43); s=seed
 # Model relatively flat packed earth, with compressed areas alternating with coarser ones.
 vx=X+.085*perlin(X*5,Y*4,s+12); vy=Y+.085*perlin(X*4,Y*5,s+93)
 a=perlin(vx*4.1,vy*4.3,s+4)
 a2=perlin(vx*2.1+3,vy*2.2-1,s+83)
 c=perlin(vx*12.3,vy*11.5,s+9)
 c2=perlin((vx+vy*.27)*18,vy*17.6,s+70)
 e=perlin(vx*40,vy*44,s+53)
 f=perlin(vx*89,vy*77,s+22)
 flint=perlin(vx*105,vy*114,s+38)
 rough=smooth(-.11+mask_offset,.28+mask_offset,a2*.46+a*.54)
 rock=np.zeros_like(X,dtype=np.float32)
 sediment=np.zeros_like(X,dtype=np.float32)
 for i in range(1390):
  x,y=r.uniform(0,S,2); k,l=int(x),int(y); zz=float(np.clip(r.lognormal(1.12,.88),.7,13.0))
  if r.random()>.19+.68*rough[l,k]:continue
  win=int(zz*2.0+3); x0=max(0,k-win);x1=min(S,k+win);y0=max(0,l-win);y1=min(S,l+win)
  xx=np.arange(x0,x1)[None,:]-x; yy=np.arange(y0,y1)[:,None]-y
  a0=r.uniform(0,math.tau); vv=(yy*math.sin(a0)+xx*math.cos(a0))/r.uniform(.50,1.4);ww=yy*math.cos(a0)-xx*math.sin(a0)
  zeta=np.linalg.norm(np.array(np.broadcast_arrays(vv,ww)),axis=0)/zz
  u=clip(1-(zeta+(e[y0:y1,x0:x1]+.4*flint[y0:y1,x0:x1])*.25)**2)
  pats=(rock if r.random()>.2 else sediment)
  if pats is rock: pats[y0:y1,x0:x1]=np.maximum(pats[y0:y1,x0:x1],u**1.22*zz*r.uniform(.07,.15))
  else:pats[y0:y1,x0:x1]+=u**1.12*zz*r.uniform(.03,.13)
 relief=a*b*9.3+c*mid*6.8+c2*mid*3.3+(e*.57+f*.34)*grit*5.6+rock-sediment*.60
 dy,dx=np.gradient(gaussian_filter(relief,blur))
 norm=np.sqrt(1+dx**2+dy**2)
 shade=1+((.52+.52*dx+.68*dy)/norm-.52)*shadow*2.0
 shade=np.clip(shade,.66,1.32)
 local_ao=np.clip((gaussian_filter(relief,3.5)-relief)*.24*bump,0,.21)
 grain=f*.094+flint*.075 + gritpatch*(smooth(.28,.49,flint)-smooth(.25,.55,-flint)*.85)*.20
 ground=.52+(.39*a2+.28*a+.16*c+.13*c2+.095*e+.045*f)*mottled
 col=pal(ground,'654632','8d664b','b48a66')
 gray=col@THRESH; col=mix(gray[...,None],col,1+hot)
 col*=((shade*(1-local_ao))*(1+grain*grit*2+.044*rough+wear*(smooth(.4,.75,rock)-.4*smooth(.35,.8,sediment))*.15))[...,None]
 col=(col-100)*(1+wear*.04)+100+brightness
 im=Image.fromarray(np.uint8(np.clip(col,0,255)));im.putalpha(Image.fromarray(OUTLINE));return im

QQ=[0, 5, 13, 25, 42, 60, 78, 90, 96, 100]
def normalize(img,cfg):
 a=np.asarray(img.convert('RGB'),np.float32)
 strength,damping,pitch,chroma=cfg["tone"];lum=a@THRESH
 old=np.percentile(lum[MASK],QQ); new=np.array(cfg["tone_quantiles"])
 # Match broad tone and neighbor-scale contrast without copying reference pixels.
 drift=(new-old)
 drift[0]=drift[1];drift[-1]=drift[-2]
 fine=lum-gaussian_filter(lum,.82)
 medium=gaussian_filter(lum,1.9)-gaussian_filter(lum,7.2)
 lift=(np.interp(lum,old,drift)*strength-damping*fine+pitch*medium)[...,None]
 out=a+lift
 colorpush=(np.array(cfg["target_mean"])-out[MASK].mean(0))
 # Hue-only correction to target deep olive vs. bright chartreuse, warm vs. orange.
 colorpush=colorpush-(colorpush@THRESH)
 out+=colorpush[None,None,:]*chroma
 o=Image.fromarray(np.uint8(np.clip(out,0,255)));o.putalpha(img.getchannel('A'));return o

if __name__=="__main__":
 p=argparse.ArgumentParser(description="Render Wesnoth material studies as transparent PNGs.")
 p.add_argument("kind",choices=["grass","dirt"])
 p.add_argument("--seed",type=int)
 p.add_argument("--out",default=None)
 a=p.parse_args()
 cfg=json.loads(Path(__file__).with_name("presets.json").read_text())[a.kind]
 art=(meadow if a.kind=="grass" else trail)(seed=cfg["seed"] if a.seed is None else a.seed,**cfg["settings"])
 normalize(art,cfg).save(a.out or f"{a.kind}-procedural.png",optimize=True)
