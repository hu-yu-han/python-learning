#设计一个类
class Student:
    name = None
    gender = None
    nationality = None
    age = None
    native_place = None
    def say(self):
        print(self.name,1)
        print(self.age)
        print(self.native_place)
#创建一个对象(打印表格)
stu_1 = Student()
#对象属性进行赋值(填写表格)
stu_1.name= "林彪"
stu_1.age = 17
stu_1.gender = "男"
stu_1.nationality = "中国"
stu_1.native_place = "湖北黄冈"
#获取记录信息
print(stu_1.name)
print(stu_1.age)
print(stu_1.native_place)
print(stu_1.nationality)
print(stu_1.gender)
stu_1.say()



class Student1:
    name = None
    age = None

    def __init__(self,name,age,msg):
        self.name = name
        self.age = age
        print(f"hi,everyone,{msg}")

stu = Student1("huyuhan",17,"111")
print(stu.name)
print(stu.age)


class information():
    name = None
    age = None
    native_place = None

    def __init__(self,name,age,native_place,num1,num2):
        self.name = name
        self.age = age
        self.native_place = native_place
        if num2 <= 10 :
            print(f"""                  请输入学生姓名：{self.name}
                  请输入学生年纪：{self.age}
                  请输入学生地址：{self.native_place}
                  当前完成第{num1}个学生信息录入，共需录入10人
                  第{num1}位信息为:【学生姓名：{self.name},年纪：{self.age},地址：{self.native_place}】
                  接下来为第{num2}位录入
        """)
        else :
            print(f"""                  请输入学生姓名：{self.name}
                  请输入学生年纪：{self.age}
                  请输入学生地址：{self.native_place}
                  当前完成第{num1}个学生信息录入，共需录入10人
                  第{num1}位信息为:[学生姓名：{self.name},年纪：{self.age},地址：{self.native_place}
                  所有学生信息录入完毕
                            """)
num1 = 1
num2 = 2
for w in range(1,11):
    a = input("姓名")
    b = input("年纪")
    c = input("地址")
    inf =  information(a,b,c,num1,num2)
    num1 += 1
    num2 += 1


























