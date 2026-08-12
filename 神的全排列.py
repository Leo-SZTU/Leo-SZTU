
n=int(input("输入要全排列的数字"))
path=[]
used=[False]*(n+1)

def dfs(depth):
    if depth==n:
        print(path)
        return

    for i in range(1,n+1):
        if used[i]:
            continue

        used[i]=True
        path.append(i)
        dfs(depth+1)
        used[i]=False
        path.pop()

dfs(0)
input("按回车键退出...")