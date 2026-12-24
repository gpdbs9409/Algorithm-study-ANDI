[백준 1926번 그림](https://www.acmicpc.net/problem/1926) · 실버 1

## 문제

격자에서 값이 1인 칸들이 상하좌우로 이어져 있으면 한 그림이다. 그림의 넓이는 그 그림에 속한 칸의 개수다.

- **입력** — 첫 줄에 격자의 행과 열 개수가 주어진다. 각 행의 값은 0과 1이며 공백으로 구분된다.
- **출력** — 첫 줄에 그림의 개수, 둘째 줄에 가장 넓은 그림의 넓이. 그림이 없으면 둘 다 `0`이다.

## 예제

### 예제 1

**입력**

```text
6 5
1 1 0 1 1
0 1 1 0 0
0 0 0 0 0
1 0 1 1 1
0 0 1 1 1
0 0 1 1 1
```

**출력**

```text
4
9
```

## 답

```python
from collections import deque

#import sys
#sys.stdin = open("input.txt", "r")

y,x=map(int,input().split())
maps=[list(map(int,input().split())) for _ in range(y)]
#print(maps)

direction=[[0,1],[0,-1],[1,0],[-1,0]]
visited=[[False]*x for _ in range(y)]
area=[]
now_area=0


for ny in range(y):
    for nx in range(x):
        #print(f'{ny},{nx}점 부터 탐색합니다.')
        queue=deque()

        if not visited[ny][nx] and maps[ny][nx]==1:

            queue.append([ny,nx])
            visited[ny][nx]=True
            #print(f'{len(area)}번째 공간을 탐색시작합니다.')
            now_area=1


            while queue:

                dy,dx=queue.popleft()
                #print(f'BFS탐색이 시작됩니다. {dy},{dx}부터 시작해요')

                for i in range(4):
                    close_y=dy+direction[i][0]
                    close_x = dx + direction[i][1]

                    if 0<=close_y<y and 0<=close_x<x and not visited[close_y][close_x] and maps[close_y][close_x]==1:
                        queue.append([close_y,close_x])
                        visited[close_y][close_x] = True
                        #print('append')
                        now_area+=1
            area.append(now_area)

print(len(area))
print(max(area,default=0))
```
