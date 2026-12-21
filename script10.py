name_list = ["5",5,True]
print(name_list)
print(type(name_list))
a = [[1,5],5]
print(a)

my_list = [1,5,6,]
index  = my_list.index(5)
print(index)
print(type(index))
my_list[0] = 5
print(my_list)
my_list.insert(1,5)
my_list.append(5)
print(my_list)
my_list2 = [1,2]
my_list.extend(my_list2)
print(my_list)
del my_list[2]
a = my_list.pop(0)#可以作为返回值
print(my_list)
print(a)
b =my_list.count(5)
print(b)
c= my_list.index(5)
print(c)

students_age = [21,25,21,23,22,20]
students_age.append(31)
print(students_age)
age2 = [29,33,30]
students_age.extend(age2)
print(students_age)
students_age.pop(0)
print(students_age)
students_age.pop(-1)
print(students_age)
s = students_age.index(31)
print(s)


num1 = [1,2,3,4,5,6,7,8,9,10]
num2 = []
num3 = []
def a():
    index = 0
    while index < len(num1):
        if num1[index] % 2 ==0:
            s = num1[index]
            num2.append(s)
        index += 1
    print(f"通过while循环，从列表{num1}中取出偶数，组成新列表{num2}")

def b():
    for n in num1:
        if n % 2 != 0:

            num3.append(n)
    print(f"通过while循环，从列表{num1}中取出奇数，组成新列表{num3}")

a()
b()

num4 = ('zhoujielun',11,['football','music'])
z = num4.index(11)
print(z)
d = num4[1]
print("名字叫",d)
del num4[2][0]
print(num4)
num4[2][:] = 'coding','python'
print(num4)

str = "itcast itheima huyuhan"
q = str.count("it")
print(f"字符串{str}里面有{q}个it")
str1 = str.replace(" ","|")
print(str1)
list = str1.split("|")
print(list)

f = "0123"
g = f[3:1: -1]
print(g)

a = {"hu"}
a.add(1)
print(a)

q = {1,1,5,6}
w = len(q)
print(w)
for x in q:
    print(x)

a = set()
my_list = ["黑马","传智","黑马","传智","itcast","itheima","itheima","itcast","best"]
for v in my_list:
    a.add(v)
print(f"有列表为{my_list}")
print(a)

a = {1:"hu",2:"yu",3:"han"}
keys = a.keys()
print(keys)
print(type(keys))

d = {"hu":{"部门":"科技部","工资":3000,"级别":1},
     "yu":{"部门":"市场部","工资":5000,"级别":2},
     "han":{"部门":"市场部","工资":7000,"级别":3},
     "li":{"部门":"科技部","工资":4000,"级别":1},
     "liu":{"部门":"市场部","工资":6000,"级别":2}}
print(d)
for key in d:
   d2 = d[key]["级别"]
   if d2 == 1:
       d2 += 1
       d[key]["级别"] = d2
       g = d[key]["工资"] + 1000
       d[key]["工资"] = g

print(d)

num = 0
with open(r"C:\1\新建 DOCX 文档.txt", encoding="utf-8") as f:
    for line in f:
        line1 = line.split()
        for i in line1:
            if i == "itheima":
                num += 1
    print(num)

try:
    print(gg)
except Exception as e:
    print(e)




#import my_module
#my_module.test(10,20)


import mypkg.my1
mypkg.my1.info_print1()

















