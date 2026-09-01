activities=[(1,4),(3,5),(0,6),(5,7),(3,8),(5,9),(6,10),(8,11),(8,12),(2,13),(12,14)]

activities.sort(key=lambda x:x[1])

count=0
last_end=-1
for start,end in activities:
    if start>=last_end:
        count+=1
        last_end=end

print(f"最多能参加{count}个")
input("按回车键退出...")

