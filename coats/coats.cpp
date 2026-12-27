// Exact expected lifts. Guests leave in uniformly random order, so only pile SIZES matter.
// usage: coats P N extra(0/1)
#include <bits/stdc++.h>
using namespace std; typedef vector<int> S; int P,N,X;
void gen(int m,int p,int mx,S&c,vector<S>&o){ if(p==1){ if(m<=mx){c.push_back(m);o.push_back(c);c.pop_back();} return;}
 for(int a=min(m,mx);a*p>=m;a--){c.push_back(a);gen(m-a,p-1,a,c,o);c.pop_back();}}
uint64_t key(S s){ sort(s.rbegin(),s.rend()); uint64_t k=0; for(int a:s)k=k*512+a; return k;}
int main(int c,char**v){P=atoi(v[1]);N=atoi(v[2]);X=atoi(v[3]);
 unordered_map<uint64_t,double> W; W[key(S(P,0))]=0; double worstgain=0; long improved=0; 
 for(int m=1;m<=N;m++){ vector<S> st; S t; gen(m,P,m,t,st); unordered_map<uint64_t,double> V; V.reserve(st.size()*2);
  // best way to spread d lifted coats over the other piles, by enumeration
  for(auto&s:st){ double tot=0; for(int i=0;i<P;i++) for(int d=0;d<s[i];d++){ S q=s; q[i]=s[i]-1-d; vector<int> o; for(int j=0;j<P;j++) if(j!=i)o.push_back(j);
     double best=1e18; function<void(int,int)> rec=[&](int k,int r){ if(k==(int)o.size()-1){ int sv=q[o[k]]; q[o[k]]+=r; best=min(best,W[key(q)]); q[o[k]]=sv; return;}
        int sv=q[o[k]]; for(int e=0;e<=r;e++){q[o[k]]=sv+e;rec(k+1,r-e);} q[o[k]]=sv;}; rec(0,d); tot+=d+best;}
   V[key(s)]=tot/m; }
  W=V; if(X){ bool ch=true; while(ch){ch=false; for(auto&s:st){ double&w=W[key(s)]; for(int i=0;i<P;i++)for(int j=0;j<P;j++) if(i!=j&&s[i]){S q=s;q[i]--;q[j]++; double z=1+W[key(q)]; if(z<w-1e-9){w=z;ch=true;}}}}
   for(auto&s:st){ double g=V[key(s)]-W[key(s)]; if(g>1e-7){ improved++; if(improved<=6||g>worstgain+.05){printf("  tidying helps: m=%d piles",m);for(int a:s)printf(" %d",a);printf(" gain %.4f\n",g);} worstgain=max(worstgain,g);} } }
  if(m<=8||m%10==0||m==N){ S one(P,0); one[0]=m; double mn=1e18; S bs; for(auto&s:st) if(V[key(s)]<mn){mn=V[key(s)];bs=s;} 
   printf("m=%d one-pile start %.6f  best start %.6f (",m,V[key(one)],mn); for(int a:bs)printf(" %d",a); printf(" )  best/m^2 %.5f\n",mn/m/m);}
 } printf("improved states %ld, largest gain %.4f\n",improved,worstgain);}
