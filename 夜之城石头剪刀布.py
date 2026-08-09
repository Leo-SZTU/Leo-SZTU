print("欢迎来到夜之城")
print("你接下来将通过石头剪刀布来决定你的去留")
print("游戏开始")
print("=" * 40)
import random
score = 0
while True:
    secret = random.choice(["石头", "剪刀", "布"])
    guess = None
    while True:
        guess = input("请出拳（石头/剪刀/布）：")
        if guess in ["石头", "剪刀", "布"]:
            break
        print("输入不合法，请重新输入！")
    if guess == secret:
        print("平")
        score += 0
    elif (guess == "石头" and secret == "剪刀") or (guess == "剪刀" and secret == "布") or (
            guess == "布" and secret == "石头"):
        (print("你赢了"))
        score += 1
    else:
        print("你输了")
        score -= 1
    again = input("再来一局？(是/不)")
    if again not in["是","不"]:
        print("输入不合法，请重新输入！")
        continue
    if again != "是":
        break
print("最终战绩:" + str(score))
input("按回车键退出...")
