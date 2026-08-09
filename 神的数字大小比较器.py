nums=input("请输入数字并用空格相隔：")
nums=nums.split(" ")
nums=[int(i) for i in nums]

n=len(nums)
for i in range(n-1):
    for j in range(n-1-i):
        if nums[j]>nums[j+1]:
            temp=nums[j]
            nums[j]=nums[j+1]
            nums[j+1]=temp

print(f"排列如下：{nums}")
input("按回车键退出...")
