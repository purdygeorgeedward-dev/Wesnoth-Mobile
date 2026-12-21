#version 300 es
precision highp float;
precision highp int;

// A single seeded surface in world coordinates; uHex only masks the preview.
uniform vec2 uResolution;
uniform vec2 uCenter;
uniform float uSpan;
uniform float uAngle;
uniform int uSeed;
uniform int uHex;
uniform int uDetail;
uniform vec4 uStyle; // dune height / phase warp / ripple relief / plain relief
uniform vec4 uGrade; // grid amount / warmth shift / preview grid radius / extra relief
out vec4 fragColor;

const float TAU=6.28318530718;
const float R3=1.73205080757;
vec2 rot(vec2 p,float a) { return mat2(cos(a),sin(a),-sin(a),cos(a))*p; }

uint mixbits(uint h){
    h=(h^(h>>16u))*0x7feb352du;
    h=(h^(h>>15u))*0x846ca68bu;
    return h^(h>>16u);
}
float rnd(ivec2 i,uint k){
    uint h=uint(i.x)*0x9e3779b9u^uint(i.y)*0x85ebca77u^uint(uSeed)*0xc2b2ae3du^k*0x27d4eb2du;
    return float(mixbits(h)>>8u)/16777216.0;
}
float noise2(vec2 p,uint phase){
    ivec2 i=ivec2(floor(p)); vec2 f=fract(p);
    f=f*f*(3.0-2.0*f);
    return mix(mix(rnd(i,phase),rnd(i+ivec2(1,0),phase),f.x),
               mix(rnd(i+ivec2(0,1),phase),rnd(i+ivec2(1,1),phase),f.x),f.y);
}

// Windward face rises slowly; a narrow lee face falls into shade.
float duneH(float p) {
    float t=fract(p), crest=.735;
    float a=smoothstep(0.,crest,t);
    float b=1.0-smoothstep(crest,1.,t);
    return t<crest? pow(a,1.25):b;
}
float terrainHeight(vec2 p,float stepPx){
    vec2 v=rot(p,-.43);
    float curve=sin(v.y*1.31+.7+float(uSeed%31)*.18)*.30
               +sin(v.y*.56+v.x*.48)*.27;
    float warp=(noise2(v*vec2(.48,.78),10u)-.5)*1.65
               +(noise2(v*vec2(1.2,1.68),11u)-.5)*.33;
    float phase=v.x*1.09+curve+warp*uStyle.y+float(uSeed%103)*.13;
    float terrainRegion=.68*noise2(v*vec2(.55,.70),13u)
                        +.32*noise2(v*vec2(.92,.96),24u);
    float mass=smoothstep(.25,.70,terrainRegion);
    float forkPhase=phase*.70+v.y*.29+.35*cos(v.y*1.66+v.x*.7)+.39;
    float aligned=duneH(phase)*mass;
    float subsidiary=duneH(forkPhase)*(.15+.13*noise2(v*.72,26u))*(1.-mass);
    float dunes=uStyle.x*.34*(aligned+subsidiary);
    float base=uStyle.w*(.047*noise2(v*vec2(1.1,1.7),14u)
                          +.008*sin(TAU*(v.x*4.2+.18*v.y+warp*.46)));
    if (uDetail==0) return dunes+base;
    float rippleBend=noise2(v*vec2(3.6,5.5),16u);
    float rp=(v.x+.14*v.y)*19.2+.58*sin(v.y*5.1+v.x*2.5)
             +1.8*phase+1.83*rippleBend;
    float line=pow(.5+.5*cos(TAU*rp),2.25);
    float rippleFade=1.-smoothstep(.009,.029,stepPx);
    float waveDepth=smoothstep(.10,.82,noise2(v*vec2(4.1,2.2),18u));
    return dunes+base+uStyle.z*.0087*waveDepth*line*rippleFade;
}

float clipHex(vec2 p){
    p=abs(p);
    return max(p.x-R3*.5,(p.y-1.+p.x/R3)*R3*.5);
}
vec2 nearestHex(vec2 p){
    vec2 ax=vec2(p.x/R3-p.y/3.,2.*p.y/3.);
    vec3 h=vec3(ax.x,-ax.x-ax.y,ax.y);
    vec3 c=floor(h+.5), d=abs(c-h);
    if (d.x>d.y && d.x>d.z) c.x=-c.y-c.z;
    else if(d.y>d.z) c.y=-c.x-c.z;
    else c.z=-c.x-c.y;
    return c.xz;
}

vec3 sandMaterial(vec2 p,float stepPx){
    float e=max(.0025,stepPx*.70);
    float dx=(terrainHeight(p+vec2(e,0),stepPx)-terrainHeight(p-vec2(e,0),stepPx))/(2.*e);
    float dy=(terrainHeight(p+vec2(0,e),stepPx)-terrainHeight(p-vec2(0,e),stepPx))/(2.*e);
    vec3 n=normalize(vec3(-dx,-dy,1.));
    vec3 sun=normalize(vec3(-.83,.58,.54+uGrade.w));
    float light=max(0.,dot(sun,n));
    float side=noise2(p*.68,19u);
    float tone=.63*side+.37*noise2(p*2.6,20u);
    vec3 pale=vec3(.955,.847,.644);
    vec3 ochre=vec3(.813,.660,.435);
    vec3 base=mix(ochre,pale,smoothstep(.14,.85,tone));
    base+=vec3(.035,-.002,-.026)*uGrade.y;
    float fine=(noise2(p*88.,22u)-.50)*(.066*(1.-smoothstep(.004,.014,stepPx)));
    float grains=(noise2(p*249.,23u)-.50)*(.070*(1.-smoothstep(.0017,.0050,stepPx)));
    vec3 daylight=base*(.64+.47*light)+(max(light-.35,0.)*.14)*vec3(1.,.96,.85);
    vec3 cooled=daylight+vec3(-.055,-.031,-.005)*(1.-smoothstep(0.,.58,light))*uStyle.x;
    return clamp(cooled+fine+grains,0.,1.);
}
float pebble(vec2 p,vec2 c,vec2 r,float ang,float px,vec3 rockTint,inout vec3 rgb){
    vec2 q=rot(p-c,ang)/r;
    float len=length(q);
    float theta=atan(q.y,q.x);
    float edge=1.0+.11*cos(5.*theta+.55)+.09*cos(3.*theta-1.4);
    vec2 shade=rot(p-c-vec2(.022,-.018),ang)/r;
    float sh=(1.-smoothstep(.83,1.54,length(shade)))*.29;
    rgb*=1.-sh;
    float mask=1.-smoothstep(edge-px/r.x,edge+px/r.x,len);
    vec2 f=floor(q*2.4+.5)/2.4;
    vec3 n=normalize(vec3(f, sqrt(max(.06,1.-dot(f,f)))));
    float l=clamp(dot(n,normalize(vec3(-.7,.5,.67))),0.,1.);
    float st=(noise2(p*113.,40u)-.5)*.11*(1.-smoothstep(.005,.014,px));
    vec3 hue=mix(rockTint*.53,rockTint*1.46,l)+st;
    float rim=(1.-smoothstep(.01,.055,abs(q.x+.40*q.y+.18)))*.074;
    rgb=mix(rgb,hue+rim,mask);
    return mask;
}
float lineDistance(vec2 p,vec2 a,vec2 b) {
    vec2 ab=b-a;
    return length(p-a-ab*clamp(dot(p-a,ab)/max(dot(ab,ab),1.e-8),0.,1.));
}
void tuft(vec2 p,vec2 c,float radius,float angle,float px,inout vec3 rgb) {
    vec2 z=p-c;
    float shade=1.-smoothstep(.15,1.18,length((z-vec2(.013,-.015)*radius/.09)/vec2(radius,radius*.6)));
    rgb*=1.-shade*.27;
    vec2 q=rot(z,angle)/radius;
    float aa=px/radius;
    for (int i=0;i<8;++i){
        float t=float(i)/7.;
        vec2 middle=vec2((t-.5)*.84,.25+.15*sin(t*8.));
        vec2 end=vec2((t-.5)*1.70,.58+.28*sin(t*11.+2.1));
        float d=min(lineDistance(q,vec2(0.),middle),lineDistance(q,middle,end));
        float m=1.-smoothstep(.009,.021+aa,d);
        vec3 color=mix(vec3(.34,.34,.16),vec3(.80,.69,.33),.25+.62*fract(t*3.7));
        rgb=mix(rgb,color,m*.93);
    }
}
vec3 scatter(vec2 p,float px,vec3 rgb) {
    // Seeded optional accents, separately switchable from the sand material.
    const float spacing=.62;
    ivec2 cell=ivec2(floor(p/spacing));
    vec2 c=(vec2(cell)+vec2(.22+.56*rnd(cell,35u),.22+.56*rnd(cell,36u)))*spacing;
    float choice=rnd(cell,37u);
    float k=rnd(cell,38u);
    vec2 q=p-c;
    if (dot(q,q)>.01765) return rgb;
    float cover=noise2(c*1.1,44u);
    if (choice<.14 && cover>.35) {
        const vec3 boulder=vec3(.405,.374,.327);
        float f=mix(.64,1.34,k);
        pebble(p,c+vec2(.067,-.038),vec2(.039,.026)*f,3.*k,px,boulder*.95,rgb);
        pebble(p,c-vec2(.068,.011),vec2(.028,.023)*f,5.*k,px,boulder*1.10,rgb);
        pebble(p,c,vec2(.060,.046)*f,4.*k,px,boulder,rgb);
        pebble(p,c+vec2(.021,.063),vec2(.016,.012)*f,1.,px,boulder,rgb);
    } else if (choice>.88 && cover>.31) {
        float f=mix(.7,1.28,k);
        tuft(p,c,.105*f,k*1.62-.55,px,rgb);
    }
    return rgb;
}
void main(){
    float px=uSpan/uResolution.x;
    vec2 p=uCenter+rot((gl_FragCoord.xy-.5*uResolution)*px,uAngle);
    float aa=max(px,.0003);
    vec2 ax=nearestHex(p);
    vec2 ctr=vec2(R3*(ax.x+ax.y*.5),1.5*ax.y);
    float d=clipHex(p-ctr);
    if (uHex==1) {
        d=clipHex(p-uCenter);
        if (d>aa) {fragColor=vec4(0.);return;}
    }
    if(uGrade.z>0. && max(max(abs(ax.x),abs(ax.y)),abs(ax.x+ax.y))>uGrade.z) {
        fragColor=vec4(0.);return;
    }
    vec3 rgb=sandMaterial(p,px);
    if (uDetail==2) rgb=scatter(p,px,rgb);
    float grid=(1.-smoothstep(aa*.45,aa*1.42,abs(d)))*uGrade.x;
    float alpha=uHex==1 ? 1.-smoothstep(-aa*.65,aa*.65,d):1.;
    fragColor=vec4(mix(rgb,vec3(.192,.155,.112),grid),alpha);
}
