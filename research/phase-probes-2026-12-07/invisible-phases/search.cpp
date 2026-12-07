#include <bits/stdc++.h>
using namespace std;
using Row=array<int,16>;
int rankmod(vector<Row> A,int n,int p){
 int m=A.size(),r=0;
 for(auto &a:A)for(int j=0;j<n;j++)a[j]=(a[j]+p)%p;
 for(int j=0;j<n&&r<m;j++){
  int i=r;while(i<m&&!A[i][j])i++;if(i==m)continue;
  swap(A[r],A[i]);
  int v=1;while(v*A[r][j]%p!=1)v++;
  for(int t=j;t<n;t++)A[r][t]=A[r][t]*v%p;
  for(i=r+1;i<m;i++)if(auto h=A[i][j])for(int t=j;t<n;t++)A[i][t]=(A[i][t]-h*A[r][t]+p*p)%p;
  r++;
 }
 return r;
}
int main(){
 mt19937 rng(1456211);
 int got[6]={};
 for(int trial=0;trial<800000;trial++){
  int n=8+rng()%8,B=2*n+rng()%(5*n+1);
  set<int>s{0,B};while((int)s.size()<n)s.insert(rng()%(B+1));
  vector<int>a(s.begin(),s.end());
  vector<int> known(2*B+1,-1);vector<Row> rows;
  for(int i=0;i<n;i++)for(int j=i;j<n;j++){
   int u=a[i]+a[j];if(known[u]<0)known[u]=i*n+j;
   else {Row z{};z[i]++;z[j]++;z[known[u]/n]--;z[known[u]%n]--;rows.push_back(z);}
  }
  if((int)rows.size()<n-2)continue;
  for(int q: {3,5}) if(got[q]<3&&rankmod(rows,n,q)<n-2&&rankmod(rows,n,101)==n-2){
    cout<<trial<<" "<<q;
    for(int z:a)cout<<" "<<z;
    cout<<endl;got[q]++;
  }
  if(got[3]>=3&&got[5]>=3)break;
 }
}
