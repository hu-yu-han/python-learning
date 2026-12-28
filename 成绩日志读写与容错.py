with open("raw_scores.txt", "w", encoding="utf-8") as f:
    f.write("张三,88\n")
    f.write("李四,95\n")
    f.write("王五,缺考\n")
    f.write("\n")
    f.write("赵六,72\n")

count = 0
list0 = list()

with open("raw_scores.txt", "r", encoding="utf-8") as f:
    #print(f.readlines())
    for line in f.readlines():
        line = line.strip()
        if line == "":
            continue
        #print(line)
        line_num = line.split(",")
        #print(line_num)
        h = line_num[1]
        try :
            h = int(line_num[1])
            print(line_num[0],h)
            #global count
            count += 1
            #global list0
            list0.append(h)
        except Exception as e:
            print(f"{line_num[0]}:{line_num[1]}")
print(f"有效人次为{count}")
print(list0)
average = sum(list0) / len(list0)
print(average)
print(type(average))
print(f"平均分: {average:.2f}")
with open("report.txt", "w", encoding="utf-8") as f:
    f.write(f"有效人数: {count}\n")
    f.write(f"平均分: {average:.2f}\n")
