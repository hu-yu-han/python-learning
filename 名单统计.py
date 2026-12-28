raw_data = [
    " zhangsan-软件 ",
    "LISI-软件",
    "wangwu-计科 ",
    "zhangsan-软件",
    " zhaoliu-数媒",
    "lisi-软件"
]
a = 0
d = set()
while a < len(raw_data):
    z = raw_data[a].strip().lower()
#.strip()去空格，.lower()变小写
    d.add(z)
    a += 1
print(d)
d = list(d)
print(d)
#d = str(d).split("-")
#print(d)
f = list()
g = set()
for x in d:
    x1 = x.split("-")
    num = x1[0]
    subject = x1[1]
    f.append(subject)
    g.add(num)
print(f)
counts = {}
for s in f:
    if s in counts:
        counts[s] += 1
    else:
        counts[s] = 1
print(counts)
print(len(g))
g = list(g)
print(g[ : : -1])
