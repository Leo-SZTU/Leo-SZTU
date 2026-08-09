#要求：输入年份和月份，输出该月有多少天。
month=int(input("请输入月份"))
if month in[1,3,5,7,8,10,12]:
    print("该月份有31天")

elif month ==2:
    year = int(input("请输入年份"))
    if (year % 4 == 0 and year % 100 != 0 or year % 400 == 0):
        print("该年2月天数为29天")
    else:
        print("该年2月天数为28天")


else:
    print("该月份有30天")

input("按回车键退出...")

