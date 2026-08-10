def fib(n):
    if n<=2:
        return 1
    return fib(n-1)+fib(n-2)

n=int(input("请输入一个数字:"))

print(fib(n))
input("按回车键退出...")

