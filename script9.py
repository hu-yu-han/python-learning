for i in range(1,3):
    print("world")
    for n in range(1,3):
        print("hello")
        continue
        print("world")
    for k in range(1, 3):
        print("world")
#continue只可以控制所在循环的中断

for k in range(1, 3):
    print("hello")
    for r in range(1,3):
        print("hello")
        break
        print("world")
        for k in range(1, 3):
            print("world")
#break中断整个循环

account = 10000
for n in range(1,21):
    import random
    num = random.randint(1,10)
    if num < 5:
        print(f"员工{n},绩效分为{num},低于5分，不发工资，下一位。")
    if num >= 5:
        account = account - 1000
        print(f"员工{n},绩效分为{num},发放1000元,当前剩余{account}元。")
    if account <= 1000:
        break
print("工资发完")
#或者先用continue判断绩效

a = 0
str = "apple"
for n in str:
    print(n)
    a = a + 1
print(f"字符串{str}的单词数是{a}")

def len(date):
    count = 0
    for s in date:
        count = count + 1
    print(f"字符串{date}的单词数是{count}")
#提前写好的函数
len(str)
str1 = "huyuhan"
len(str1)

def hi():
    print("hi")
hi()

def main(x,y):
    a = x*y
    print(f"{x}*{y}={a}")
main(1,2)
main(8,6)

def num(a):
    if a > 37.5:
        print("要隔离")
    if a <= 37.5:
        print("请进")

num(36.8)
num(37.5)
num(37.8)
print(type(num))
result1 = num(a)
print(type(result1))
print(result1)


def x(a , b):
    result = a * b
    return result
    print("你好")
#return后面的代码不运行

h = x(5,9)
#h是随机定义的，可更换
print(h)

def check(age):
    if age > 18:
        return "请进"
    else:
        return None

print(check(14))
print(check(21))

name = None
print(name)
print(type(name))

def add(a,b):
    """
    add函数可以接受两个函数进行两数相加的功能
    :param a:
    :param b:
    :return:

    """

    result = a + b
    print(f"两数相加的结果是:{result}")
    return result

add(1,2)
print(add(1,2) + add(3,4))
#鼠标悬停时候可以查看该内容在说明文档的定义

def num1():
    print("1")

def num2():
    print("2")
    num1()
    print("3")

num2()

def test_a():
    num11 = 100
    print(num11)

test_a()
#print(num11)
#局部变量出了函数就无法使用

num10 = 200
def test_b():
    global num10 #上面被下面覆盖
    print(num10)


def test_c():
    global num10
    num10 = 100  #局部变量
    print(num10)

test_b()
test_c()
print(num10)

f = 1

def add(value):
    return f + value

#f = add(int(input("请输入一个数字：")))
print(f)

money = 500000
name = input("姓名")
def num1():
    print(f"你的余额为{money}")

def num2():
    global money
    a = input()
    money = int(a)+money
    print(f"存入{a},你的余额为{money}")

def num3():
    global money
    a = input()
    money = money-int(a)
    print(f"取出{a},你的余额为{money}")

def num4():
    while True:
        print("你好，胡宇涵，请选择操作：")
        print("1表示查询")
        print("2表示存入")
        print("3表示取出")
        print("任意值退出")
        choice = int(input("请输入："))
        if choice == 1:
            num1()
        elif choice == 2:
            num2()
        elif choice == 3:
            num3()
        else:
            print("退出")
            break


if name == "胡宇涵" :
    num4()

name_list = ["5",5,True]
print(name_list)
print(type(name_list))
a = [[1,5],5]
print(a)


















































































































































