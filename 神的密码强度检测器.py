password=input("请输入你的密码")

score=0

#第一条规则怪谈 很长
if len(password)>=8:
    score+=1
    print("运过第一关")
    print("还有第二关？")


#第二条规则怪谈 有大写
if password!=password.lower():
    score+=2
    print("运过第二关")
    print("嘿嘿还有第三关")


#第三条规则怪谈 有小写
if password!=password.upper():
    score+=2
    print("运过第三关")
    print("666还有第四关")


#第四条规则怪谈 数字
for character in password:
    if character.isdigit():
        score+=3
        print("运过第四关")
        print("不活了还有第五关")
        break




#第五条规则怪谈 特殊符号
for character in password:
    if character in"!@#$%^&*()":
        score+=4
        print("苟过最后一关")
        print("气运加身 真龙之子")
        break





print(f"总分：{score}/12")
input("按回车键退出...")
