#include <metal_stdlib>
using namespace metal;
struct V {float4 p,n,c,b;};
struct Out {float4 p [[position]]; float3 N,pos; float4 color; float metal;};
struct Uniform {float4x4 cam;float4 info;};
constant float3 light=float3(-.458,-.491,.741);
float4 shadowPos(float3 p){
    float3 u=normalize(cross(float3(0,0,1),light)),v=cross(light,u);
    return float4(dot(p,u)/300,dot(p,v)/300,.5-dot(p,light)/800,1);
}
float3 bend(float4 data,constant float *W){
    float u=W[uint(abs(data.x))]*data.y, v=W[uint(abs(data.z))]*data.w;
    return float3(data.x<0?u:0,0,data.x>0?u:0)+float3(data.z<0?v:0,0,data.z>0?v:0);
}
vertex float4 shadow(uint id [[vertex_id]],device const V* a [[buffer(0)]],constant float *W [[buffer(3)]],constant float4x4 * T [[buffer(1)]]){
    float4 p=a[id].p;
    return shadowPos((T[uint(p.w)]*float4(p.xyz+bend(a[id].b,W),1)).xyz);
}
vertex Out vs(uint id [[vertex_id]],device const V* a [[buffer(0)]],constant float *W [[buffer(3)]],constant float4x4 * T [[buffer(1)]],constant Uniform &f [[buffer(2)]]){
    V v=a[id];float4x4 M=T[uint(v.p.w)];
    float3 p=(M*float4(v.p.xyz+bend(v.b,W),1)).xyz;
    float3 q=(p-f.cam[3].xyz)*float3x3(f.cam[0].xyz,f.cam[1].xyz,f.cam[2].xyz);
    float4 proj=float4(q.xy*f.cam[3].w*float2(1,16./9),-q.z-1,-q.z);
    return {proj,(M*float4(v.n.xyz,0)).xyz,p,v.c,v.n.w};
}
fragment float4 fs(Out o [[stage_in]],constant Uniform &f [[buffer(2)]],depth2d<float> shadowMap [[texture(0)]]){
    float3 N=normalize(o.N),V=normalize(f.cam[3].xyz-o.pos),C=o.color.xyz;
    if(dot(N,V)<0)N=-N;
    float3 S=shadowPos(o.pos+N*.18).xyz;
    float2 st=S.xy*float2(.5,-.5)+.5;
    constexpr sampler cmp(coord::normalized, address::clamp_to_edge,filter::linear,compare_func::less_equal);
    float lit=0;
    for(int i=0;i<16;i++){
        float t=i*2.39996;
        float2 r=float2(cos(t),sin(t))*sqrt(float(i)+.5)*.00098;
        lit+=shadowMap.sample_compare(cmp,st+r,S.z-.00045+length(r)*.7);
    }
    lit=any(abs(S.xy)>.993)?1:lit/16;
    float3 R=reflect(-V,N);
    float edge=pow(saturate(1-dot(V,N)),3.);
    float3 rim=normalize(float3(.5,1,.52));
    float3 sky=float3(.39,.6,.91);
    float3 diff=C*(float3(.35,.369,.46)*(.85+.32*N.z)+float3(1.4,1.21,.99)*lit*saturate(dot(N,light)) + sky*.94*saturate(dot(N,rim)));
    float3 gloss=mix(float3(.055),C,o.metal*.8);
    float3 spec=gloss*(1.65*lit*pow(saturate(dot(R,light)),9.)+sky*2.1*pow(saturate(dot(R,rim)),15.)+
        .78*exp(-pow(abs(R.x-.73)*8,2.))*saturate(R.z+.27)+.57*exp(-pow(abs(R.z-.58)*12,2.)));
    // Wide warm bounce on the left and a tall softbox on the right.
    float strip=exp(-pow(abs(R.x+.18*R.y+.28)*5.9,2.))*smoothstep(-.2,1.,R.z);
    float window=smoothstep(.70,.98,dot(R,normalize(float3(.65,.34,1.))));
    float3 tint=float3(1.,.86,.69);
    float flux=dot(o.pos,float3(1.,.36,.3));
    float streak=1.+.1*sin(flux*.06);
    float3 metalTint=.5*sqrt(C)+.5*C;
    float3 ink=diff*(1.-o.metal*.43)+spec*.84+edge*sky*(.146+o.metal*.49);
    float3 c=ink*float3(1.12,1.07,1.03)+metalTint*(tint*strip*.65+sky*.38*window)*o.metal*streak;
    c+=float3(.16,.18,.22)*window*.061;
    c*=1.-.19*smoothstep(155.,355.,length(o.pos.xy));
    if(o.color.w==2)c=C*(.89+lit*.11)*(.34+.92*exp(-length(o.pos.xy)/440.));
    if(o.color.w==1)c=mix(float3(.04,.073,.095),float3(.14,1.61,2.67),f.info.z);
    return float4(c,1/o.p.w);
}
kernel void finish(texture2d<float,access::sample> tex [[texture(0)]],device uchar4 *out [[buffer(0)]],constant Uniform &f [[buffer(1)]],device const uchar4* overlay [[buffer(2)]],constant float *meta [[buffer(3)]],uint2 gid [[thread_position_in_grid]]){
    uint w=uint(f.info.x),h=uint(f.info.y);
    if(gid.x>=w||gid.y>=h)return;
    constexpr sampler spl(coord::pixel,address::clamp_to_edge,filter::linear);
    float2 uv=(float2(gid)+.5)*(tex.get_width()/float(w));
    float4 a=tex.sample(spl,uv);
    float depth=a.w;
    float3 color=a.xyz;
    float ao=0;
    float radius=clamp(3.*tex.get_width()*f.cam[3].w/depth,12.,95.);
    float3 glow=0;
    float twist=fract(sin(dot(float2(gid),float2(47.16,11.19)))*933.21);
    for(int i=0;i<18;i++){
        float t=i*2.39996+twist;
        float2 offset=float2(cos(t),sin(t))*(radius*(i+.75)/18.);
        float4 x=tex.sample(spl,uv+offset),y=tex.sample(spl,uv-offset);
        float2 d=depth-float2(x.w,y.w);
        float2 occ=smoothstep(float2(.17),float2(.4+float(i)*.12),d)*(1.-smoothstep(4.,21.,abs(d)));
        ao+=max(occ.x+occ.y-.89,.0f);
        glow+=max(x.xyz-1.12,0.)+max(y.xyz-1.12,0.);
    }
    color=color*exp(-ao*.126)+glow*.003;
    float2 screen=(float2(gid)+.5)/float2(w,h)-.5;
    color*=1.05-.64*dot(screen,screen);
    float3 rgb=pow(saturate((color*(2.12*color+.17))/(color*(1.95*color+.65)+.13)),float3(.47));
    out[gid.y*w+gid.x]=uchar4(uchar3(saturate(rgb+((twist-.5)/255))*255.),255);
    if(meta[0]>0){
        float2 scale=float2(1920.f/float(w),1080.f/float(h));
        float2 Q=(float2(gid)+.5f)*scale;
        float2 target=float2(meta[1],meta[2]);
        float dir=meta[5];
        float localT=fmod(f.info.w,96.);
        float appear=smoothstep(0.,10.,localT);
        float depart=smoothstep(88.,96.,localT);
        float dy=round((target.y-540.)*.134+13.*(1.-appear)-7.*depart);
        float dx=round(-dir*(1.-appear)*16.);
        float2 start=float2(meta[3]+(dir>0?550.:0.)+dx,meta[4]+dy);
        float2 elbow=start+float2(dir*max(30.f,abs(target.x-start.x)*.29f),0.);
        float2 seg=target-elbow;
        float2 arm=elbow-start;
        float dist=min(length(Q-start-arm*saturate(dot(Q-start,arm)/max(.01f,dot(arm,arm)))),length(Q-elbow-seg*saturate(dot(Q-elbow,seg)/max(.01f,dot(seg,seg)))));
        float tip=length(target-Q);
        float3 mint=float3(.49,1.,.87);
        float l=appear*(1.-depart*.8);
        float ray=saturate((dist-1.)/1.3);
        rgb=mix(rgb,rgb*.28f,l*saturate((4.-dist)/2.)*saturate((tip-11.)*.6));
        rgb=mix(rgb,mint,(1.-ray)*l*saturate((tip-12.)*.6));
        rgb=mix(rgb,float3(.03,.11,.16),l*saturate(15.-tip)*.79);
        rgb=mix(rgb,mint,l*max(saturate(3.-abs(tip-11.5)),saturate(5.5-tip)));
        float ripple=17.+22.*fract(localT/48.);
        rgb=mix(rgb,mint,l*saturate(1.6-abs(tip-ripple))*.5*(1.-fract(localT/48.)));
        float2 uv2=Q;
        if(Q.y>169.&&Q.y<910.)uv2-=float2(dx,dy);
        uint2 xy=uint2(clamp(uv2,float2(0.),float2(1919.,1079.)));
        float4 card=float4(overlay[xy.y*1920+xy.x])/255.;
        rgb=mix(rgb,card.xyz,card.w*(Q.y>160.&&Q.y<914.?(.89+.11*appear):1.));
        out[gid.y*w+gid.x+(meta[0]>1.5?w*h:0)]=uchar4(uchar3(saturate(rgb)*255.),255);
    }
}
