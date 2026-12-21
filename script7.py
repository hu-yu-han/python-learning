name = "胡宇涵"
age = 17
message = "我叫“%s”，我今年%s岁了" % (name, age)

print(message)
num_int = int(1.5)
print(type(num_int), int(1.5))

num = 178.00
message1 = "我叫“%s”，我今年%.1d岁了，我的身高是%.2f" % (name, age, num)
print(message1)

num1 = 11
num2 = 11.34
print("数字11的宽度限制是5，所以结果是：%5d"% num1,"数字11.34的宽度限制为7，精度为2，所以结果为：%7.2f"%num2)

name = "胡宇涵"
age = 17
num = 178.00
print(f"我的名字是{name},今年{age},身高{num}")

print(type(1*1))
print("1*1的结果是：%d"%(1*1))
print(f"1*1的代码是：{1*1}")
print("字符串在python中的类别是%s"%type("字符串"))
#不存变量可以直接代入格式化

print(f"公司的名称是：{"传智播客"},股票代码：{"003032"},当前股价：{19.99}")
print("每日增长系数为：%.1f"%1.2+"，经过%d天的增长后，股价达到了：%.2f"%(7,71.63))
#也可以先定义，如name = 11
num1 = 19.99
num2 = 1.2
num3 = 7
print(num1*num2**num3)
a = num1*num2**num3
print("%.2f"%a)
