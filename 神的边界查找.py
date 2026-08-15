nums=input("输入一个有序数字列表:")
nums=nums.split()
nums=[int(i) for i in nums]

target=int(input("请输入目标值："))

def find_first(nums,target):
    left,right=0,len(nums)-1
    while left<=right:
        mid=(left+right)//2
        if nums[mid]<target:
            left=mid+1
        else:
            right=mid-1
    return left

def find_last(nums,target):
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] > target:
            right = mid - 1
        else:
            left = mid+1
    return right


first = find_first(nums, target)
last = find_last(nums, target)
count = last - first + 1
if first >= len(nums) or nums[first] != target:  # target 不存在时
    count = 0
print(f"数字 {target} 出现 {count} 次")
input("按回车键退出...")
