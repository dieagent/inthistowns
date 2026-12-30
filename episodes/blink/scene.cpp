#include "../../src/cast.hpp"
vector<unsigned char> frame(int index,int width){
 double t=index/24.;
 if(t>=14)t=(t-15.)*1.;
 Town a(width,t);
 Pose root;
 double hit=max(0.,t-2.25);
 double shake=.119*sin(hit*56)*exp(-6*hit);
 double z=(t<4.1?3.37*t:13.81),run=1-step(3.57,4.11,t);
 double shut=.31*step(4.15,6.19,t)*(1-step(6.29,6.7,t))+step(1.76,1.98,t)-step(2.18,2.25,t)+step(8.65,8.93,t);
 double talk=(step(7.1,7.24,t)-step(8.21,8.43,t)+step(12.67,12.8,t)-step(13.36,13.46,t))*abs(sin(22*t));
 double kind=step(9.19,10.66,t);
 if(t<1.25){
 double u=step(-1.45,1.25,t);
 a.look({.38*sin(2*t),1.22,z+5.98-u*.94},{0,2.67,z},58,.042*sin(t*3));
 }else if(t<2.25){
 a.look({-.174,2.38,z+2.95-.75*step(1.25,2.08,t)},{0,2.278,z},51);
 }else if(t<4.125){
 a.look({-.57+.53*hit,.882+shake,z+5.57+.37*hit},{.08,3.54+shake,z},66,-.052*exp(-hit*2));
 }else if(t<6.5){
 a.look({.67-.28*(t-4.125),2.29,z+3.94-.41*(t-4.125)},{0,2.06,z},48);
 }else if(t<9.25){
 double u=step(6.5,8.8,t);
 a.look({-.571+.52*u,2.35,z+2.948-.86*u},{.148*(1-u),2.167,z},51,.037*sin(4*t));
 }else if(t<10.708){
 double u=step(9.25,10.71,t);
 a.look({.515-.41*u,1.6+.39*u,z+4.97-.57*u},{0,3.81-1.032*u,z},62);
 }else if(t<12.5){
 a.look({-.436+.27*(t-10.71),2.48,z+3.76-.35*(t-10.71)},{0,2.26,z+.51},43);
 }else{
 a.look({.473-.34*(t-12.5),2.33,z+4.32+.4*(t-12.5)},{0,1.88,z},47);
 }
 a.street(0);
 bool reveal=t>=9.25&&t<12.5;
 double d=t<2.25?11.8-t*1.28:3.96-.9*step(2.25,4.1,t);
 if(reveal)d=2.551;
 double size=reveal?1.84:t<2.25?3.232:2.876;
 Pose g=root.at({.225*sin(5*t),reveal?-.29*kind:.15*abs(sin(5*t)),z-d},0,0,.035*sin(4*t),size);
 a.giant(g,kind,run*sin(4.53*t));
 if(reveal){
 // Track the offering hand back into the shoulder.
 V A=g.pos({.984,1.89,.32}),B={1.04*(1-step(9.38,10.785,t)),.295+1.28*step(9.38,10.785,t),z-1.42+1.13*step(9.38,10.785,t)};
 for(int i=0;i<=12;i++){
 double u=i/12.;V c=mix(A,B,u);c.y-=.736*sin(u*PI);
 a.box(root.at(c,-.71,.28),{},{.8,.717,.837},i==10?0xe79721:0x373655,.47);
 }
 }
 if(reveal){
 double u=step(9.38,10.785,t);
 a.palm(root.at({1.04*(1-u),.47+1.28*u,z-.67+1.13*u},0,0,.037*sin(5*t),1.076));
 }else{
 a.kit(root.at({.115*run*sin(6.5*t),0,z}),run,shut,step(12.2,12.57,t),talk,t>=12.5);
 if(t>=6.5&&t<9.25){
 double u=step(6.5,8.47,t);
 a.moth(root.at({.837*(1-u)+.078+.077*sin(8*t)*(1-u),2.205+.615*(1-u)+.153*sin(12*t)*(1-u),z+.689+.11*(1-u)},0,0,.5*(1-u)));
 }}
 if(hit>0&&hit<1.25)for(int i=0;i<32;i++){
 double x=.74+noise01(i)*1.21;
 a.box(root.at({i%2?x:-x,(5+noise01(3*i)*5)*hit-9*hit*hit,z-1.18+hit},hit*7,hit*4),{},{.132,.157,.121},0x795666,.26);
 }
 for(int i=0;i<96;i++){
 V p={(noise01(i*23)-.5)*6,.44+fract(noise01(i*34)+t*.097)*5,z-4+noise01(i*4)*5.35};
 double k=.007+.02*noise01(i*138);
 a.lamp(root.at(p,0,0,t*2+i),{k,k*1.6,k},0xffb243,.25);
 a.halo(p,.112,{87,47,8});
 }
 double lid=step(1.97,2.14,t)-step(2.19,2.30,t)+step(8.86,9.097,t)-step(9.21,9.46,t);
 if(lid>0)for(int j=0;j<a.h;j++)for(int i=0;i<a.w;i++){
 double v=abs(2.*j/a.h-1)+.073*pow(2.*i/a.w-1,2);
 a.pixels[i+j*a.w]=mix(a.pixels[i+j*a.w],rgb(0x200f26),step(.99,1.06,v+lid*1.1));}
 return a.finish();
}
int main(int argc,char**argv){
 int w=atoi(argv[1]);vector<int> ids;
 if(argc>2)for(int i=2;i<argc;i++)ids.push_back(atoi(argv[i]));
 else for(int i=0;i<360;i++)ids.push_back(i);
 #pragma omp parallel for ordered schedule(dynamic) num_threads(6)
 for(int i=0;i<int(ids.size());i++){
 auto data=frame(ids[i],w);
 #pragma omp ordered
 fwrite(data.data(),1,data.size(),stdout);
 }
}
