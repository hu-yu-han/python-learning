"""print("请告诉我你是谁？")
name = input()
print(name)
a = "我知道你"
print("111,%s"%a)
#数字
num = input("请告诉我你的手机密码")
print("好的谢谢你")
print("你的手机密码类型是；%s"%num ,type(num))
num = int(num)
print("你的手机密码类型是；%d"%num ,type(num))
#或者直接int(input())"""
"""user_name = input("请输入您的账号名字")
user_type = input("请输入您的账号级别")
print(f"您好{user_name},您是尊贵的{user_type}")"""

#__________________________________________________________________________________________
result = "a"=="b"
print(result)
print(type(result))
bool_1 = True
bool_2 = False
print(f"bool_1的内容是{bool_1}"+f"bool_2的类型是{type(bool_2)}")
print("10==10的结果是:",10==10)
print("10!=10的结果是:",10!=10)
print("1000<=100的结果是:",1000<=100)
# 一行定义布尔值：True / False 是 Python 的关键字，首字母必须大写
is_ok = True
a = bool("0")
type(a)
print(type(a))
print(a)

#___________________________________________________________________________________________
梦想 = "去南京"
#梦想 = input()
if 梦想== "去南京":
    print("我们就在一起")
age = 17#条件不成立不输出
if age>=18:
    print("我们成年了")
print("时间过得好快啊")

#___________________________________________________________________________________________
print("欢迎来到黑马游乐园，儿童免费，成人收费。")
#age = input("请输入你的年龄")
age = "16"
if age>="18":
#if int(age)>=18:
    print("您已经成年，游玩需要补票10元")
else:
    print("您是未成年，可以免费游玩")
print("祝您游玩愉快！")

#____________________________________________________________________________________________
print("欢迎来到黑马动物园。")
#tall = int(input("请输入你的身高（厘米）："))
#if tall>120 :
   #print("你的身高超出120cm，游玩需要购票10元。")
#else :
    #print("你的身高未超过120cm，可以免费游玩。")
print("祝您游玩愉快！")

#____________________________________________________________________________________________
"""num = 10
print("你有三次机会，尝试在1-10这十个数字中猜出我的答案")
if int(input("请输入第一次猜想的数字："))==num:
    print("恭喜你一次就猜出来了！")
    
elif int(input("不对，请再猜一次吧："))==num:
    print("恭喜你，这次猜对了！")
    
elif int(input("不对哦，再试一次吧"))==num:
    print("哈哈，恭喜你猜对了！")
    
else :
    print("Sorry，全部猜错了，我想的是：10")"""

#____________________________________________________________________________________________
"""if 30>int(input("请输入你的年龄："))>=18:
    print("年龄达标，继续判断")
    
    if int(input("请输入入职时长"))>2 :
        print("可以")
        
    elif int(input("请输入级别"))>3 :
        print("可以")"""

#____________________________________________________________________________________________
"""import random
num1 = random.randint(1,10)
print("请在1-10之间猜出正确数字，你有三次机会尝试")
if (a :=int(input("第一次")))!=num1:
    if a>num1:
        print("大了")
    else :
        print("小了")

    if (b := int(input("第二次")))!=num1:
        if b>num1:
            print("大了")
        else :
            print("小了")

        if int(input("第三次")) != num1:
            print("结束了，你没有猜对")
        else :
            print("结束了，你正好猜对")
    else :
        print("正确")
else :
    print("正确")"""

#____________________________________________________________________________________________
i = 1
a = 1
while i<101 :
    print(a)
    i += 1
    a = a+i
#典例
#sum = 0
#i = 1
#while i<101 :
#   sum += i
#  i += 1
# print(sum)

#____________________________________________________________________________________________
"""import random
num1 = random.randint(1,10)
flag = True

a = 0
while flag:
    guess_num = int(input("猜的数"))
    a += 1
    
    if guess_num == num1 :
        flag = False
        print("对了")
        print(a)
        
    elif guess_num > num1 :
        print("大了")
    else :
        print("小了")"""
#通过定义一个bool类型变量

#____________________________________________________________________________________________
print("hello",end="")
print("world")
print("你好 \t主持人")
print("你好呀\t好久不见")

i = 1
while i<=9:
    j = 1
    while j<=i:
        print(f"{j}*{i}={i*j}\t",end = "")
        j += 1
    i += 1
    print()

name = "huyuhan"
for a in name:
    print(a)
    print()

name ="itheima is a brand of itcast"
A = 0
for num in name:
    print(num)
    if num == "a":
        A += 1
print(f"a的个数为{A}")

num1 = 5
num2 = 12
range(num1,num2,3)
for i in range(num1,num2,3):
    print(i)
#步长不写的话默认是1

for x in range(10):
    print("我喜欢你")

num = 100
range(1,num)
A = 0
for i in range(1,num):

    if i % 2 == 0:
        A += 1
print(f"1到100（不包含100本身）范围内，有{A}个偶数")

i = 99
for i in range(1,100):
    print(i)

print(i)#可以访问最后一行，但不规范
#想访问的话参考197行先定义出来，更规范

#for循环9*9
for x in range(1,10):
    i = 1
    while i <= x:
        #或者for j in range(1,1+i)
        print(f"{i}*{x}={i*x}\t",end = "")
        i += 1
    print()

for s in range(1,10):
    for j in range(1,1+i):
        print(f"{s}*{j}={s*j}\t",end = "")
    print()




































