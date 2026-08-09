

contacts=[]



while True:
    print("1.添加工具人")
    print("2.查看所有工具人")
    print("3.查找工具人")
    print("4.神懒得找了，想要退出")
    choice=input("请选择")

    #下面为不同选择的结果
    if choice=="4":
        break

    elif choice=="1":
        name=input("请输入名字")
        phone=input("输入手机号码")
        city=input("输入所在城市")
        person={"name":name,"phone":phone,"city":city}
        contacts.append(person)
        print("添加成功")

    elif choice=="2":
       if    len(contacts)==0:
        print("列表为空")
       else:
           for person in contacts:
               print("name:",person["name"],"phone",person["phone"],"city",person["city"])

    elif choice=="3":
        search= input("输入想要找的牛马")
        found=False
        for person in contacts:
            if person["name"]==search:
                print(f"找到了!手机号码：{person['phone']},城市：{person['city']}")
                found=True
        if not found:
           print("查无此人")
input("按回车键退出...")
