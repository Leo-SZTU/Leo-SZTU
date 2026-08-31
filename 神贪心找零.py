coins=[100,50,20,10,5,1]
n=int(input("要凑的钱："))
count=0

for coin in coins:
    count+=n//coin
    n=n%coin

print(f"最少要{count}张")
input("按回车键退出...")