
# 学生成绩排名系统

scores = [90, 60, 100, 75, 85]

print("===== 学生成绩排名 =====")

print("原始成绩：", scores)

# 从高到低排序
scores.sort(reverse=True)


print("排名结果：", scores)
scores.sort()
print("排序后的成绩：", scores)

# 输出第一名
print("第一名成绩：", scores[0])

# 输出最后一名
print("最后一名成绩：", scores[-1])

#hello