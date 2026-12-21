"""
Python 基础学习汇总
=========================================================
汇报人：胡宇涵
整理日期：2026-11-26
"""


def section(title):
    """统一的小标题打印，让输出更容易看清章节。"""
    print()
    print("=" * 62)
    print(title)
    print("=" * 62)


# ==========================================================
# 第一部分  数据类型与 type()
# 来源：script4.py（开头）、script3.py（开头）
# 知识点：
#   1. Python 最常用的三种类型：int 整数、float 浮点数、str 字符串
#   2. type() 用来查看一个值属于哪种类型
#   3. 有没有小数点是区分 int 和 float 最直观的标志
# ==========================================================
def part1_数据类型():
    section("第一部分  数据类型与 type()      [来源：script4.py / script3.py]")

    print(type(666))                      # <class 'int'>     整数
    string_type = type("胡宇涵")
    print(string_type)                    # <class 'str'>     字符串

    name = 111.10                         # 写 111.10，但打印出来是 111.1
    name_type = type(name)
    print(name_type)                      # <class 'float'>   浮点数
    print(name)                           # 111.1  末尾多余的 0 被省略

    a = 1
    print(type(a))                        # <class 'int'>

    # 另一个来源：script3.py 开头两行，打印数字与字符串
    print(666)                            # 666
    print(13.14)                           # 13.14
    print("黑马程序员")                     # 黑马程序员


# ==========================================================
# 第二部分  算术运算符与复合赋值
# 来源：script5.py
# 知识点：
#   1. + - * / // % ** 七种运算符
#   2. "/" 是真除法，结果一定是 float（3/1 也得 3.0）
#   3. "//" 是整除，只要商，不要余数；"%" 是取余，只要零头
#   4. 优先级：先乘除后加减，"**" 最高
#   5. 复合赋值 num *= 5 等价于 num = num * 5
# ==========================================================
def part2_算术运算符():
    section("第二部分  算术运算符与复合赋值      [来源：script5.py]")

    print("1*3=", 1 * 3)                  # 1*3= 3
    print("1/3=", 1 / 3)                  # 1/3= 0.3333333333333333
    print("1**3=", 1 ** 3)                # 1**3= 1        幂运算
    print("3/1=", 3 / 1)                  # 3/1= 3.0       真除法，整除也是 float
    print("3//1=", 3 // 1)                # 3//1= 3        整除，得到整数商
    print("3%1=", 3 % 1)                  # 3%1= 0         取余

    # 优先级：先算 2*3，再算 1+6
    num = 1 + 2 * 3
    print(num)                            # 7
    num *= 5                              # 等价 num = num * 5
    print(num)                            # 35
    num //= 10                            # 35 // 10 = 3（商是 3，余数是 5）
    print(num)                            # 3
    num %= 2                              # 3 % 2 = 1
    print(num)                            # 1
    num **= 2                             # 1 ** 2 = 1
    print(num)                            # 1


# ==========================================================
# 第三部分  变量、print 输出与条件判断
# 来源：script3.py（钱包余额）、script2.py（成绩等级）
# 知识点：
#   1. 变量就是"名字 = 值"，同一个名字可以反复赋值覆盖
#   2. print 用逗号可以一次输出多个值，中间自动加空格
#   3. input() 拿到的永远是字符串，比较大小前必须 int() 转换
#   4. if / elif / else 从上往下判断，命中一个就不再往下走
# ==========================================================
def part3_变量与条件判断():
    section("第三部分  变量、print 与条件判断      [来源：script3.py / script2.py]")

    # —— 钱包余额例子（script3.py）——
    money = 50
    money = money - 10                    # 变量被新值覆盖
    print(money)                          # 40
    print("现在是下午一点，钱包余额剩余：", money)
    print("现在是下午两点，钱包余额剩余：", money)
    print("现在是下午三点，钱包余额剩余：", money)

    money1 = 50
    print("当前钱包余额：", money1)        # 50
    money2 = 5
    print("购买了冰淇淋，花费：", money2)  # 5
    money3 = 10
    print("购买了可乐，花费：", money3)    # 10
    money = money1 - money2 - money3
    print("最终，钱包剩余：", money)       # 35

    # —— 成绩等级例子（script2.py）——
    # 原文件写法：score = int(input("请输入成绩："))
    score = int("95")
    if score >= 90:
        print("优秀")
    elif score >= 80:
        print("良好")
    elif score >= 70:
        print("中等")
    elif score >= 60:
        print("及格")
    else:
        print("不及格")


# ==========================================================
# 第四部分  字符串：引号、转义、拼接
# 来源：script6.py
# 知识点：
#   1. 单引号 ' 和双引号 " 效果相同
#   2. 三个连续引号可以写多行字符串（换行都会保留）
#   3. 字符串里要包含引号，用反斜杠转义 \"，或者外层换一种引号
#   4. 逗号是"分开两个值"，加号是"合并成一个值"
# ==========================================================
def part4_字符串():
    section("第四部分  字符串：引号、转义与拼接      [来源：script6.py]")

    name1 = '胡宇涵'
    name2 = "胡宇涵"
    name3 = """
胡
宇
涵
"""
    print(name1)
    print(name2)
    print(name3)

    # 让输出的文字本身带双引号：\" 表示一个普通的引号字符
    name = "\"胡宇涵\""
    print("我的名字是", name)             # 我的名字是 "胡宇涵"

    # 逗号 vs 加号
    print(11, 11)                         # 11 11   两个独立的值
    print("年龄", 18)                     # 年龄 18  类型不同也能并排输出
    print("年龄" + str(18))               # 年龄18   先转成字符串才能相加
    print(1, 2)                           # 1 2
    print(1 + 2)                          # 3       先做加法，再输出结果


# ==========================================================
# 第五部分  print 格式化：% 占位符、宽度与精度、f-string
# 来源：script7.py
# 知识点：
#   1. %s 任何值按字符串显示，%d 整数，%f 小数
#   2. %.2f 表示保留 2 位小数；%.1d 对整数表示"至少 1 位数字"
#   3. %7.2f 表示总共占 7 个字符宽、保留 2 位小数
#   4. f-string：f"……{变量}……"，冒号后可加格式 f"{x:.2f}"
# ==========================================================
def part5_格式化输出():
    section("第五部分  print 格式化      [来源：script7.py]")

    name = "胡宇涵"
    age = 17
    height = 178.00

    message = "我叫“%s”，我今年%s岁了" % (name, age)
    print(message)                        # 我叫“胡宇涵”，我今年17岁了

    message1 = "我叫“%s”，我今年%.1d岁了，我的身高是%.2f" % (name, age, height)
    print(message1)                       # ……我今年17岁了，我的身高是178.00

    # 宽度与精度
    num1 = 11
    num2 = 11.34
    print("宽度限制是5：%5d" % num1)      # 前面补空格，凑够 5 个字符宽
    print("宽度7、精度2：%7.2f" % num2)   # 11.34 前面补空格，共占 7 位

    # f-string 写法（更现代，不用数 %s 的个数）
    print(f"我的名字是{name},今年{age},身高{height}")   # 身高178.0（默认最短形式）

    # 表达式中直接格式化
    print(type(1 * 1))                    # <class 'int'>
    print("1*1的结果是：%d" % (1 * 1))     # 1*1的结果是：1
    print(f"1*1的代码是：{1 * 1}")         # 1*1的代码是：1
    print("字符串在python中的类别是%s" % type("字符串"))  # <class 'str'>

    # 不经过变量，直接把值放进格式化字符串
    print(f"公司的名称是：{'传智播客'}，股票代码：{'003032'}，当前股价：{19.99}")

    # % 的前后拼接：字符串 + 字符串
    print("每日增长系数为：%.1f" % 1.2 + "，经过%d天的增长后，股价达到了：%.2f" % (7, 71.63))

    # 复合运算：19.99 * 1.2 ** 7，先算幂再算乘
    price, rate, years = 19.99, 1.2, 7
    total = price * (rate ** years)
    print(total)                          # 71.62778419199998
    print(f"{total:.2f}")                 # 71.63


# ==========================================================
# 第六部分  类型转换：int() / float() / str()
# 来源：script4.py
# 知识点：
#   1. int("666") 把数字字符串转成整数；int(1.5) 直接砍掉小数
#   2. float(789) 把整数转成浮点，结果 789.0
#   3. str(6.5) 把数字转成字符串
#   4. int() 只认纯整数的字符串，"789.0" 和汉字都会报 ValueError
# ==========================================================
def part6_类型转换():
    section("第六部分  类型转换      [来源：script4.py]")

    str_num = int("666")                  # 字符串 -> 整数
    print(type(str_num), str_num)         # <class 'int'> 666

    print(int("666"), int("666"))         # 666 666

    float_str = str(5 + 1.5)              # 先算 6.5，再转成字符串
    print(type(float_str), float_str)     # <class 'str'> 6.5

    float_num = float(789)                # 整数 -> 浮点
    print(type(float_num), float_num)     # <class 'float'> 789.0

    num_int = int(1.5)                    # 浮点 -> 整数，直接截断
    print(type(num_int), num_int)         # <class 'int'> 1

    # 踩坑记录：下面两种写法都会报 ValueError，用 try 包住以便文件继续运行
    for bad_text in ("南京", "789.0"):
        try:
            int(bad_text)
        except ValueError as e:
            print(f"int({bad_text!r}) 失败 -> {type(e).__name__}: {e}")

    # 想转 "789.0" 这种带小数点的，要先 float() 再 int()
    print(int(float("789.0")))            # 789


# ==========================================================
# 第七部分  综合小项目：tkinter 画爱心并弹窗
# 来源：script1.py
# 知识点：
#   1. 用 math.sin / math.cos 生成心形坐标
#   2. tkinter 的 Toplevel 创建小窗口，attributes('-topmost', 1) 置顶
#   3. random.choice 从列表里随机取颜色和文字
#   说明：这是图形程序，运行会连续弹出 70 个窗口，需手动关闭。
#         为了汇总文件能一次跑完，默认不调用；想看效果，把 main() 里的
#         part7_图形小项目() 取消注释即可。
# ==========================================================
def part7_图形小项目():
    section("第七部分  综合小项目：tkinter 爱心弹窗      [来源：script1.py]")

    import tkinter as tk
    import random
    import math
    import time

    tips = ["胡宇涵", "莲塘一中", "江财", "09", "01", "04", "123"]
    colors = ["pink", "lightblue", "lightgreen", "lemonchiffon", "plum"]

    def heart_points(n, sw, sh):
        """按心形参数方程生成 n 个屏幕坐标点。"""
        pts = []
        for i in range(n):
            t = i / n * 2 * math.pi
            x = 16 * (math.sin(t) ** 3)
            y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
            sx = int(sw / 2 + x * 22)
            sy = int(sh / 2 - y * 22)
            pts.append((max(0, sx), max(0, sy)))
        return pts

    def create_popup(x, y, text):
        """在指定坐标弹出一个小窗口，背景随机取色。"""
        win = tk.Toplevel()
        win.geometry(f"150x60+{x}+{y}")
        win.attributes('-topmost', 1)
        bg = random.choice(colors)
        tk.Label(win, text=text, bg=bg, font=("微软雅黑", 13)).pack(expand=True)
        return win

    root = tk.Tk()
    root.withdraw()
    sw = root.winfo_screenwidth()
    sh = root.winfo_screenheight()
    points = heart_points(70, sw, sh)
    for i, (x, y) in enumerate(points):
        word = tips[0] if i == 0 else random.choice(tips)
        create_popup(x, y, word)
        root.update()
        time.sleep(0.06)
    root.mainloop()


# ==========================================================
# 主程序：按顺序执行各部分
# ==========================================================
if __name__ == "__main__":
    part1_数据类型()
    part2_算术运算符()
    part3_变量与条件判断()
    part4_字符串()
    part5_格式化输出()
    part6_类型转换()

    print()
    print("=" * 62)
    print("全部六个部分运行完毕。")
    print("=" * 62)

