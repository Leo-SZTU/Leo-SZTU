def factorial(n):
    if n<=1:
        return 1
    return n*factorial(n-1)

n=int(input("输入要阶乘的数："))


print(factorial(n))
input("按回车键退出...")