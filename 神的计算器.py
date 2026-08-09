def add(a,b):
    return a+b

def sub(a,b):
    return a-b

def mul(a,b):
    return a*b

def div(a,b):
    return a/b

while True:
    print("请选择你的英雄")
    print("1.加法")
    print("2.减法")
    print("3.乘法")
    print("4.除法")
    choice=input("请输入选择")
    if choice=="5":
        break
    #下面是加法
    elif choice=="1":
      a=int(input("请输入第一个数字:"))
      b=int(input("请输入第二个数字："))
      print(add(a,b))

    #下面是减法
    elif choice=="2":
        a=int(input("请输入第一个数字"))
        b=int(input("请输入第二个数字"))
        print(sub(a,b))

    #下面是乘法
    elif choice=="3":
        a=int(input("请输入第一个数字"))
        b=int(input("请输入第二个数字"))
        print(mul(a,b))

    #下面是除法
    elif choice=="4":
        a=int(input("请输入第一个数字"))
        b=int(input("请输入第二个数字"))
        print(div(a,b))

    else:
         print("请选择数字")
input("按回车键退出...")
