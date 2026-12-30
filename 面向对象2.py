#from random import random


class a:
    def __init__(self,a,b,c):
        self.a = a
        self.b = b
        self.c = c

    def __str__(self):
        return str(self.a)+","+str(self.b)+","+str(self.c)

a1 = a(1,2,3)
print(a1)
print(str(a1))


class b:
    def __init__(self,a,b):
        self.a = a
        self.b = b
    #def __lt__(self,other):
        #return self.a < other.a

    def __le__(self,other):
        return self.a <= other.a


b1 = b("huyuhan",11)
b2 = b("huhan",21)
print(b1>=b2)
print(b1<=b2)




class call_phone:
    __is_5g_enable = 0

    def __check_5g(self):

        if self.__is_5g_enable:
            print("5g开启")
        else :
            print("5g关闭，使用4g网络")

    def call_by_5g(self):
        self.__check_5g()
        print("正在通话")

d = call_phone()
d.call_by_5g()




class phone:
    IMEI = None
    producer = "ITCAST"

    def call_by_5g(self):
        print("使用5g网络进行通话")

class myphone(phone):
    producer = "ITHEIMA"

    def call_by_5g(self):
        print("开启CPU单核模式")
        print(f"父类的厂商是：{phone.producer}")
        print(super().producer)
        print("关闭CPU单核模式，确保性能")
q = myphone()
q.call_by_5g()



import random
num = random.randint(1,10)  #type:int
print(num)




class Animal:
    def speak(self):
        pass

class Dog(Animal):
    def speak(self):
        print("汪汪汪")

class Cat(Animal):
    def speak(self):
        print("喵喵喵")

def voice(animal:Animal):
    #pass
    animal.speak()


dog = Dog()
cat = Cat()
voice(dog)
voice(cat)









