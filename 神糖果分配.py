
g=[1,2,3,4]
s=[1,1,3]
g.sort()
s.sort()

i=0
j=0
count=0

while i<len(g)and j<len(s):
    if s[j]>=g[i]:
        count+=1
        i+=1
        j+=1
    else:
        j+=1

print(f"最多满足{count}个孩子")
input("按回车键退出...")