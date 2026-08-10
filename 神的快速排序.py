def quick_sort(lst):
    if len(lst)<=1:
        return lst
    pivot=lst[0]
    less=[x for x in lst[1:]if x <=pivot]
    greater=[x for x in lst[1:]if x >pivot]
    return quick_sort(less)+[pivot]+quick_sort(greater)

nums=input("请输入要排序的数字：")
nums=nums.split(" ")
nums=[int(i)for i in nums]

banana=(quick_sort(nums))
print(f"已经排完序了：{banana}")
input("按回车键退出...")
