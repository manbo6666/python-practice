scores = [90, 85, 78]

print("原始成绩：", scores)

# 添加成绩
scores.append(100)
print("添加后的成绩：", scores)

# 删除成绩
scores.remove(85)
print("删除后的成绩：", scores)

# 修改成绩
scores[1] = 95
print("修改后的成绩：", scores)

# 统计人数
print("学生人数：", len(scores))

print("最高分：", max(scores))
print("最低分：", min(scores))
print("总成绩：", sum(scores))
print("平均成绩：", sum(scores) / len(scores))