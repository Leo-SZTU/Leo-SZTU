
memo={}

def fib(n):
    if n<=2:
        return 1
    #下方为对斐波那契数列的优化 可以加快计算速度 减少重复计算
    if n in memo:
        return memo[n]
    result = fib(n - 1)+fib(n - 2)
    memo[n] = result
    return result

n=int(input("请输入一个数字:"))

print(fib(n))
input("按回车键退出...")






