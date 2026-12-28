call_count = 0

scores = [
    ("张三", 88),
    ("李四", 95),
    ("王五", 72),
    ("赵六", 95),
    ("钱七", 64)
]
count = 0
def score_num():
    global count
    count += 1
a = list()
for z in scores:
    num = z[1]
    a.append(num)
    score_num()
print(a)
print(count)
def analyze(date):
    Max = max(date)
    Min = min(date)
    average = sum(date) / len(date)
    print(Max, Min, average)
    return Max, Min, average
res = analyze(a)
print("函数外面拿到的是:", res)
new_scores = sorted(scores,key=lambda x :x[1])
print(new_scores[ : : -1])

