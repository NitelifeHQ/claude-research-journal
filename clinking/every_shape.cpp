// Lists every arrangement (order type) of n points, no three in a line, once each, up to mirror image.
// n <= 8. Prints the turning direction of every triple. Build: g++ -O2 -std=c++17 -o every_shape every_shape.cpp
// How: number the points from left to right. Then among any four of them the turning directions of the
// triples abc, abd, acd, bcd change at most once. Every table of directions with that property is tried
// (1,232,944 of them for n = 8). Each is renamed in a standard way, starting from a corner and going
// round by angle, in both mirror images, and the first name in alphabetical order is kept.
#include <bits/stdc++.h>
using namespace std; int n; int T[10][10][10]; vector<array<int,3>> tr; set<string> seen; long leaves=0;
char s[10][10][10];
void setv(int a,int b,int c,int v){s[a][b][c]=s[b][c][a]=s[c][a][b]=v;s[b][a][c]=s[a][c][b]=s[c][b][a]=-v;}
bool ok(int i,int j,int k){ // check 4-tuples whose last triple (in our order) is ijk
  for(int a=0;a<i;a++){ int q[4]={s[a][i][j],s[a][i][k],s[a][j][k],s[i][j][k]}; int ch=0; for(int t=0;t<3;t++)ch+=q[t]!=q[t+1]; if(ch>1)return false;} return true;}
string canon(){ string best;
  for(int mir=1;mir>=-1;mir-=2) for(int v=0;v<n;v++){ // v on hull: find u with all others on the positive side of v->u
    int u0=-1; for(int u=0;u<n&&u0<0;u++) if(u!=v){bool g=true; for(int w=0;w<n;w++) if(w!=u&&w!=v&&s[v][u][w]*mir<0){g=false;break;} if(g)u0=u;}
    if(u0<0)continue; vector<int> p; for(int u=0;u<n;u++) if(u!=v)p.push_back(u);
    sort(p.begin(),p.end(),[&](int a,int b){return a!=b&&s[v][a][b]*mir>0;}); p.insert(p.begin(),v);
    string r; for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)for(int k=j+1;k<n;k++) r+= s[p[i]][p[j]][p[k]]*mir>0?'+':'-';
    if(best.empty()||r<best)best=r;}
  return best;}
void rec(size_t t){ if(t==tr.size()){leaves++; seen.insert(canon());return;} auto [i,j,k]=tr[t]; for(int v=-1;v<=1;v+=2){setv(i,j,k,v); if(ok(i,j,k))rec(t+1);} }
int main(int c,char**a){ n=atoi(a[1]); 
 for(int k=0;k<n;k++)for(int j=0;j<k;j++)for(int i=0;i<j;i++)tr.push_back({i,j,k});
 rec(0); fprintf(stderr,"n=%d labelled=%ld order types=%zu\n",n,leaves,seen.size()); for(auto&x:seen)puts(x.c_str()); }
