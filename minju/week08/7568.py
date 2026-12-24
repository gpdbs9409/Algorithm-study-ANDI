# 7568. 덩치
# (몸무게, 키) (x,y)
# 덩치등수는 자신보다 더 큰 덩치의 사람의 수


n = int(input())
p = []
for i in range(n):
    x,y = map(int,input().split())
    p.append((x,y))

for i in range(n):
    x,y = p[i]
    count = 0
    for j in range(n):
        a,b = p[j]
        if x < a and y < b:
            count += 1
    print(count + 1, end=" ")

