n=int(input("输入一个整数："))
factors=[]
i=2
while i<=n:
    if n%i==0:
        factors.append(i)
        n=n//i
    else:
        i=i+1

print(" × ".join(map(str, factors)))
input("按回车键退出...")
        
