
text=input("输入一句英文：").split()

counts={}
for word in text:
    if word not in counts:
        counts[word]=1
    else:
        counts[word]+=1

ranking=sorted(counts.items(),key=lambda x:x[1],reverse=True)
for word,c in ranking:
    print(f"{word},{c}次")
input("按回车键退出...")


