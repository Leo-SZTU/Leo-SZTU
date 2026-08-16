#什么是素数？只能被 1 和它自己整除的数 大于 1
def is_prime(n):

    if n<=1:
        return False
    import math
    for i in range(2, int(math.sqrt(n)) + 1):
        if n%i==0:
            return False
    return True


n=int(input("输入n:"))
for num in range(2, n + 1):
    if is_prime (num):
        print(num, end=" ")
input("按回车键退出...")
