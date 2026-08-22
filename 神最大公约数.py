def gcd(a,b):
    while b!=0:
     a,b=b,a%b
    return a

a=int(input("输入第一个数："))
b=int(input("输入第二个数："))
print(f"{a} 和 {b} 的最大公约数是 {gcd(a, b)}")
input("按回车键退出...")