// Tiny CPU perspective renderer. Camera looks toward -Z. All dimensions in town units.
#include <bits/stdc++.h>
using namespace std;
constexpr double PI=3.14159265;
double sat(double x){return clamp(x,0.,1.);}
double step(double a,double b,double t){double x=sat((t-a)/(b-a));return x*x*(3-2*x);}
double fract(double x){return x-floor(x);}
double noise01(int x){unsigned y=x*217891u+313u;y^=y>>13;y*=29439213u;return (y^(y>>16))/4294967296.;}
struct V{
 double x=0,y=0,z=0;
 V operator+(V b)const{return{x+b.x,y+b.y,z+b.z};}
 V operator-(V b)const{return{x-b.x,y-b.y,z-b.z};}
 V operator*(double k)const{return{x*k,y*k,z*k};}
 V mul(V b)const{return{x*b.x,y*b.y,z*b.z};}
 double dot(V b)const{return x*b.x+y*b.y+z*b.z;}
 V cross(V b)const{return{y*b.z-z*b.y,z*b.x-x*b.z,x*b.y-y*b.x};}
 V unit()const{return *this*(1/sqrt(dot(*this)+1e-16));}
};
V mix(V a,V b,double k){return a+(b-a)*k;}
V rgb(int c){return{double(c>>16),double(c>>8&255),double(c&255)};}
struct Pose{
 V o={},x={1,0,0},y={0,1,0},z={0,0,1};
 V dir(V p)const{return x*p.x+y*p.y+z*p.z;}
 V pos(V p)const{return o+dir(p);}
 Pose at(V p,double yaw=0,double pitch=0,double roll=0,double size=1)const{
 V i=x*cos(yaw)-z*sin(yaw),k=z*cos(yaw)+x*sin(yaw);
 V j=y*cos(pitch)+k*sin(pitch); k=k*cos(pitch)-y*sin(pitch);
 return{pos(p),(i*cos(roll)+j*sin(roll))*size,(j*cos(roll)-i*sin(roll))*size,k*size};
 }
};
struct Vertex{V p,c;};
struct Stage{
 int w,h;double f,t;
 V eye,R,U,F;
 vector<V> pixels;
 vector<float> depth;
 Stage(int width,double time):w(width),h(w*16/9),t(time),pixels(w*h),depth(w*h,1000){}
 void look(V cam,V aim,double vfov,double roll=0){
 eye=cam;F=(aim-eye).unit();R=F.cross({0,1,0}).unit();
 R=R*cos(roll)+R.cross(F)*sin(roll);U=R.cross(F);
 f=h*.5/tan(vfov*PI/360);
 for(int j=0;j<h;j++)for(int i=0;i<w;i++){
 V d=(F+R*((i-w*.5)/f)+U*((h*.5-j)/f)).unit();
 double n=sin(d.x*8+d.y*18+t*.11)+.5*sin(d.y*46-13*d.x)+.31*sin(25*d.x+71*d.y);
 V sky=mix(rgb(0xffbc82),rgb(0x463f80),step(-.09,.56,d.y+.028*n));
 double k=(d-V{-.26,.25,-.93}).dot(d-V{-.26,.25,-.93});
 pixels[i+w*j]=sky+V{102,70,46}*(step(.68,1.8,n)*.58+.027/(.015+k));}
 }
 V project(V p){
 V d=p-eye;double z=d.dot(F);return {w*.5+f*d.dot(R)/z,h*.5-f*d.dot(U)/z,z};
 }
 void tri(Vertex a,Vertex b,Vertex c){
 if(min({a.p.z,b.p.z,c.p.z})<.05)return;
 int x0=max(0,(int)ceil(min({a.p.x,b.p.x,c.p.x}))),x1=min(w-1,(int)max({a.p.x,b.p.x,c.p.x}));
 int y0=max(0,(int)ceil(min({a.p.y,b.p.y,c.p.y}))),y1=min(h-1,(int)max({a.p.y,b.p.y,c.p.y}));
 if(x1<x0||y1<y0)return;
 V B=b.p-a.p,C=c.p-a.p;double area=B.x*C.y-C.x*B.y;if(abs(area)<1e-7)return;
 double dx=C.y/area,du=-B.y/area;
 for(int j=y0;j<=y1;j++){
 double q=(x0-a.p.x)*dx-(j-a.p.y)*C.x/area,r=(x0-a.p.x)*du+(j-a.p.y)*B.x/area;
 for(int i=x0;i<=x1;i++,q+=dx,r+=du){
 if(q<-.00001||r<-.00001||q+r>1.00001)continue;
 int k=i+j*w;double z=1/((1-q-r)/a.p.z+q/b.p.z+r/c.p.z);
 if(z<depth[k]){depth[k]=z;pixels[k]=a.c+(b.c-a.c)*q+(c.c-a.c)*r;}
 }}
 }
 V shade(V p,V n,V col,int glow,double z){
 V e=(eye-p).unit(),L={-.62,.65,.44};
 double l=max(0.,n.dot(L)),rim=pow(1-abs(n.dot(e)),3.)*max(0.,n.y*.4-n.x*.65-n.z*.6+.32);
 double k=max(0.,n.dot((L+e).unit()));k*=k;k*=k;k*=k;k*=k;k*=k;
 V light=V{.54,.52,.60}+V{.65,.51,.31}*l+V{.15,.17,.18}*n.y;
 V c=glow?col*1.3:col.mul(light)+V{255,164,82}*rim+V{31,26,24}*k;
 return mix(c,rgb(0xd79594),.53*step(5,36,z));
 }
 // A six-patch rounded solid. Radius 0 for architecture, 1 for ellipsoids.
 void solid(Pose m,V size,int color,double bevel=.18,int sub=4,int glow=0){
 V center=project(m.o);double rad=sqrt(size.dot(size)*m.x.dot(m.x))*.53;
 if(center.z+rad<.05)return;
 if(center.z>rad && (abs(center.x-w*.5)>w*.5+2*f*rad/center.z||abs(center.y-h*.5)>h*.5+2*f*rad/center.z))return;
 V half=size*.5,col=rgb(color);
 if(!bevel)sub=1;
 for(int face=0;face<6;face++){
 Vertex row[25],prev{},diag{};
 for(int j=0;j<=sub;j++)for(int i=0;i<=sub;i++){
 auto coord=[&](int x){double u=2.*x/sub-1;return bevel==0?u:(u==0?0:copysign(1-bevel+bevel*abs(u),u));};
 double a=coord(i),b=coord(j),s=face%2?1:-1;
 V u=face<2?V{s,a,b}:face<4?V{a,s,b}:V{a,b,s};
 V n=face<2?V{s,0,0}:face<4?V{0,s,0}:V{0,0,s};
 if(bevel){
 auto inner=[&](double x){return clamp(x,bevel-1,1-bevel);};
 V v={inner(u.x),inner(u.y),inner(u.z)};n=(u-v).unit();u=v+n*bevel;
 }
 V world=m.pos(half.mul(u)),p=project(world);
 n=m.dir({n.x/size.x,n.y/size.y,n.z/size.z}).unit();
 Vertex cur={p,shade(world,n,col,glow,p.z)};
 if(i&&j){tri(diag,prev,cur);tri(diag,row[i],cur);}
 diag=row[i];prev=row[i]=cur;
 }}
 }
 void box(Pose m,V p,V size,int color,double bevel=.16){solid(m.at(p),size,color,bevel);}
 void ball(Pose m,V p,V size,int color,int sub=6){solid(m.at(p),size,color,1,sub);}
 void lamp(Pose m,V size,int color,double bevel=.3){solid(m,size,color,bevel,4,1);}
 void halo(V p,double radius,V color){
 V a=project(p);if(a.z<=0)return;
 double r=f*radius/a.z;
 for(int j=max(0,int(a.y-r));j<=min(h-1,int(a.y+r));j++)
 for(int i=max(0,int(a.x-r));i<=min(w-1,int(a.x+r));i++){
 int k=j*w+i;if(depth[k]<a.z-radius*.65)continue;
 double u=((i-a.x)*(i-a.x)+(j-a.y)*(j-a.y))/(r*r);
 if(u<1)pixels[k]=pixels[k]+color*((1-u)*(1-u)/(1+10*u));
 }}
 vector<unsigned char> finish(){
 vector<unsigned char> file(3*w*h);
 for(int j=0;j<h;j++)for(int i=0;i<w;i++){
 int k=i+j*w;double z=depth[k],ao=0;
 for(int n=0;n<12;n++){
 static const int xx[]={1,0,-1,0,3,3,-3,-3,10,5,-10,-5},yy[]={0,1,0,-1,3,-3,3,-3,5,-10,-5,10};
 int a=i+xx[n]*w/540,b=j+yy[n]*w/540;
 if(a<0||a>=w||b<0||b>=h)continue;
 double d=(z-depth[a+b*w])/z;
 if(d>.003&&d<.22)ao+=1-d*4;
 }
 double x=i/double(w)-.5,y=j/double(h)-.5;
 V c=pixels[k]*((1-.039*ao)*(1-.42*(x*x+y*y)));
 double grain=(noise01(k)-.5)*4;
 int o=3*k;for(double a:{c.x,c.y,c.z})file[o++]=clamp(a+grain,0.,255.);
 }
 return file;
 }
};
