
scores = [60, 80, 90, 100]

print("===== 学生成绩查询系统 =====")

查询成绩 = int(input("请输入想查询的成绩："))

if 查询成绩 in scores:
    print("找到了这个成绩！")
else:
    print("没有找到这个成绩！")

print("最高分：", max(scores))
print("最低分：", min(scores))
print("平均成绩：", sum(scores) / len(scores))
