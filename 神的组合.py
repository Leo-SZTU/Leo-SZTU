n=4
k=2
path=[]

def dfs(start,depth):
    if depth==k:
        print(path)
        return
    for i in range(start, n + 1):
            path.append(i)
            dfs(i+1,depth+1)
            path.pop()

dfs(1,0)
input("按回车键退出...")