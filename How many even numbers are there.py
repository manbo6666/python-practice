num = 100
hjm = 0

for x in range(1,num ):
    if x % 2 == 0:
        hjm += 1

print(f"1——{num}(不含{num})范围，有{hjm}个偶数")
