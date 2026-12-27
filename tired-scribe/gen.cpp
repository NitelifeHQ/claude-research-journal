// gen N people M goods slip(0/1) maxv seed tries : prints unique tablets with a difficulty score
#include <bits/stdc++.h>
using namespace std; typedef vector<vector<int>> D; // cell digits (as sign ids), most significant first
int R,C; mt19937 rng;
struct T{ vector<vector<D::value_type>> c; int k; };
struct Sol{array<int,10> m;int r,c,p,d;};
int p10[5]={1,10,100,1000,10000};
int count(const T&t,vector<Sol>&out,int lim){
  int n=t.k; vector<array<int,10>> co(R+C); // linear coefs of each equation
  for(auto&x:co)x.fill(0); vector<char> lead(10,0);
  for(int i=0;i<R;i++)for(int j=0;j<C;j++){auto&v=t.c[i][j];int L=v.size(); if(L>1)lead[v[0]]=1;
    for(int q=0;q<L;q++){int w=p10[L-1-q]; co[i][v[q]]+=(j==C-1?-w:w); co[R+j][v[q]]+=(i==R-1?-w:w);}}
  int cnt=0; array<int,10> m; m.fill(-1); vector<vector<int>> s(n+1,vector<int>(R+C,0));
  function<bool(int,int)> go=[&](int z,int used)->bool{
    if(z==n){int br=-1,bc=-1,nr=0,nc=0;auto&S=s[n];
      for(int i=0;i<R;i++)if(S[i]){nr++;br=i;} if(nr>1)return false;
      for(int j=0;j<C;j++)if(S[R+j]){nc++;bc=j;} if(nc>1||nr!=nc)return false;
      if(nr==0){out.push_back({m,-1,-1,-1,-1});return ++cnt>=lim;}
      int e=S[br]*(bc==C-1?-1:1),e2=S[R+bc]*(br==R-1?-1:1); if(e!=e2)return false;
      auto&v=t.c[br][bc];int L=v.size();
      for(int q=0;q<L;q++){int w=p10[L-1-q]; if(e%w)continue; int nd=m[v[q]]-e/w; if(nd<0||nd>9||(q==0&&L>1&&nd==0))continue;
        out.push_back({m,br,bc,q,nd}); if(++cnt>=lim)return true;}
      return false;}
    for(int d=0;d<10;d++)if(!(used>>d&1)){ if(d==0&&lead[z])continue; m[z]=d; for(int e=0;e<R+C;e++)s[z+1][e]=s[z][e]+co[e][z]*d; if(go(z+1,used|1<<d))return true;}
    return false;};
  go(0,0); return cnt;}
// difficulty: nodes in a greedy search with interval + units pruning, allowing one bad row and one bad column
long diff(const T&t){int n=t.k; vector<array<int,10>> co(R+C);for(auto&x:co)x.fill(0);vector<char> lead(10,0);vector<vector<array<int,10>>> md;
  for(int i=0;i<R;i++)for(int j=0;j<C;j++){auto&v=t.c[i][j];int L=v.size();if(L>1)lead[v[0]]=1;for(int q=0;q<L;q++){int w=p10[L-1-q];co[i][v[q]]+=(j==C-1?-w:w);co[R+j][v[q]]+=(i==R-1?-w:w);}}
  array<int,10> m;m.fill(-1);long nodes=0;
  auto ok=[&](int used){int b[2]={0,0};for(int e=0;e<R+C;e++){long lo=0,hi=0;int u=0;bool uk=true;for(int z=0;z<n;z++){int c=co[e][z];if(m[z]>=0){lo+=c*m[z];hi+=c*m[z];u+=((c%10)+10)*m[z];}else{if(c%10)uk=false;int mn=lead[z]?1:0;if(c>0){hi+=c*9;lo+=c*mn;}else{lo+=c*9;hi+=c*mn;}}}
      if(lo>0||hi<0||(uk&&u%10))b[e>=R]++;} return b[0]<=1&&b[1]<=1;};
  function<void(int)> go=[&](int used){ if(nodes>200000)return; int best=-1;vector<int> bd;for(int z=0;z<n;z++)if(m[z]<0){vector<int> ds;for(int d=0;d<10;d++)if(!(used>>d&1)&&!(d==0&&lead[z])){m[z]=d;if(ok(used|1<<d))ds.push_back(d);m[z]=-1;}if(best<0||ds.size()<bd.size()){best=z;bd=ds;}}
    if(best<0)return; for(int d:bd){nodes++;m[best]=d;go(used|1<<d);m[best]=-1;}};
  go(0);return nodes;}
int main(int a,char**v){int P=atoi(v[1]),G=atoi(v[2]),slip=atoi(v[3]),mx=atoi(v[4]);rng.seed(atoi(v[5]));int tries=atoi(v[6]);R=P+1;C=G+1;
 for(int it=0;it<tries;it++){vector<vector<int>> x(R,vector<int>(C,0));for(int i=0;i<P;i++)for(int j=0;j<G;j++){x[i][j]=1+rng()%mx;x[i][G]+=x[i][j];x[P][j]+=x[i][j];x[P][G]+=x[i][j];}
  auto y=x;int sr=-1,sc=-1; if(slip){sr=rng()%P;sc=rng()%G;string s=to_string(x[sr][sc]);int q=rng()%s.size();int d=s[q]-'0';if(d==9)continue;s[q]='0'+d+1+rng()%(9-d);y[sr][sc]=stoi(s);
     string all;for(int i=0;i<R;i++)for(int j=0;j<C;j++)all+=to_string(y[i][j]);if(all.find('0'+d)==string::npos)continue;}
  T t;t.k=0;int id[10];fill(id,id+10,-1);t.c.assign(R,vector<vector<int>>(C));for(int i=0;i<R;i++)for(int j=0;j<C;j++)for(char ch:to_string(y[i][j])){int d=ch-'0';if(id[d]<0)id[d]=t.k++;t.c[i][j].push_back(id[d]);}
  vector<Sol> o;if(count(t,o,2)!=1)continue; if((o[0].r>=0)!=slip)continue;
  printf("%ld k=%d |",diff(t),t.k);for(auto&r:y){for(int z:r)printf(" %d",z);printf(" /");}
  if(slip)printf(" slip r%d c%d true %d",sr,sc,x[sr][sc]);puts("");fflush(stdout);}
}
