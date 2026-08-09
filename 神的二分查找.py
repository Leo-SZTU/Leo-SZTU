#用户输入一串已排序的数字（空格隔开）——题目保证已排序
#输入要查找的目标数字
#用二分查找找它，输出它的位置（下标）
#找不到就提示"未找到"

tje=input("从小到大输入一串已排序的数字（空格隔开）:")
tje=tje.split(" ")
tje=[int(i) for i in tje]

n=len(tje)
left=0
right=n-1
found=False
lgy=int(input("输入要查找的数字:"))
while left<=right:
    mid=(left+right)//2
    if tje[mid]==lgy:
        found=True
        break
    elif tje[mid]<lgy:
        left=mid+1

    else:
        right=mid-1


if found:print(f"找到啦！位置在{mid}")
else:print("你的列表里没有这个数字_不要碰瓷")




input("按回车键退出...")
