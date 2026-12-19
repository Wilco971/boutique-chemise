#include <math.h>
#include <string.h>
// rasterise des triangles UV, interpole K attributs par coin ; gcc -O3 -march=native -shared -fPIC
void rast(int nt,const float*uv,const float*at,int K,int W,int H,float*img,unsigned char*mask){
  for(int t=0;t<nt;t++){const float*q=uv+6*t,*a=at+3*K*t;
    float x0=q[0]*W-.5f,y0=q[1]*H-.5f,x1=q[2]*W-.5f,y1=q[3]*H-.5f,x2=q[4]*W-.5f,y2=q[5]*H-.5f;
    float d=(x1-x0)*(y2-y0)-(x2-x0)*(y1-y0); if(fabsf(d)<1e-12f)continue;
    int ax=(int)ceilf(fminf(x0,fminf(x1,x2))-.01f),bx=(int)floorf(fmaxf(x0,fmaxf(x1,x2))+.01f),ay=(int)ceilf(fminf(y0,fminf(y1,y2))-.01f),by=(int)floorf(fmaxf(y0,fmaxf(y1,y2))+.01f);
    if(ax<0)ax=0;if(ay<0)ay=0;if(bx>W-1)bx=W-1;if(by>H-1)by=H-1;
    for(int y=ay;y<=by;y++)for(int x=ax;x<=bx;x++){
      float w1=((x-x0)*(y2-y0)-(x2-x0)*(y-y0))/d,w2=((x1-x0)*(y-y0)-(x-x0)*(y1-y0))/d,w0=1-w1-w2;
      if(w0<-.002f||w1<-.002f||w2<-.002f)continue;
      float*o=img+(size_t)K*((size_t)y*W+x); for(int k=0;k<K;k++)o[k]=w0*a[k]+w1*a[K+k]+w2*a[2*K+k]; mask[(size_t)y*W+x]=1;}
  }}
