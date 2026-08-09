month_days=[31,28,31,30,31,30,31,31,30,31,30,31]




def dates_from_start(year,month,date):
    total=date
    for i in range(month-1):
        total+=month_days[i]
    if (year%4==0 and year%100!=0 or year%400==0)and month>2:
          total+=1
    return total

def total_days(year,month,day):
    days=0
    for i in range(year-1):
        if (i%4==0 and i%100!=0 or i%400==0):
            days+=366
        else:
            days+=365
    days += dates_from_start(year, month, day)
    return days


date1=input("请输入第一个具体日期:(year,month,day)")
parts1=date1.split(",")
year1=int(parts1[0])
month1=int(parts1[1])
day1=int(parts1[2])

date2=input("请输入第二个具体日期:(year,month,day)")
parts2=date2.split(",")
year2=int(parts2[0])
month2=int(parts2[1])
day2=int(parts2[2])

diff=abs(total_days(year2,month2,day2)-total_days(year1,month1,day1))
print(f"两个日期相差{diff}天")
input("按回车键退出...")
