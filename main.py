import os
def main():
    I=os.environ.get('MAKEFUN_INPUT_DIR','/input');O=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
    n0=os.listdir(I)[0]
    a=list(map(int,open(I+'/'+n0,'rb').read().split()))
    n=a[0];U=a[2::3];V=a[3::3];W=a[4::3]
    parent=list(range(n));size=[1]*n
    def find(x):
        while parent[x]!=x:
            parent[x]=parent[parent[x]];x=parent[x]
        return x
    total=taken=0
    for i in sorted(range(len(W)),key=W.__getitem__):
        ru=find(U[i]);rv=find(V[i])
        if ru!=rv:
            if size[ru]<size[rv]:ru,rv=rv,ru
            parent[rv]=ru;size[ru]+=size[rv];total+=W[i];taken+=1
            if taken==n-1:break
    open(O+'/'+n0[:-2]+'out','w').write(str(total if taken==n-1 else -1)+'\n')
main()