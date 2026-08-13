n=5
k=3
target=9
path=[]

def dfs(start,depth,total):
    if depth==k:
        if total ==target:
            print(path)
        return
    for i in range(start,n+1):
        if total+i>target:
            break
        path.append(i)
        dfs(i+1,depth+1,total+i)
        path.pop()

dfs(1, 0, 0)   # ② 开头 total 从几开始？（提示：还没选任何数，和是几？）
input("按回车键退出...")