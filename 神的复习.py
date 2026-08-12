def fac(n):
    if n<=1:
        return 1
    return n*fac(n-1)


def fib(b):
    if b<=2:
        return 1
    return fib(b-1)+fib(b-2)


def quick_sort(lst):
    if len(lst)<=1:
        return lst
    pivot=lst[0]
    less=[x for x in lst[1:]if x<=pivot]
    greater=[x for x in lst[1:]if x>pivot]
    return quick_sort(less)+[pivot]+quick_sort(greater)


print(fac(5))              # 应该 120
print(fib(10))                   # 应该 55
print(quick_sort([3, 1, 2]))     # 应该 [1, 2, 3]
input("按回车键退出...")
