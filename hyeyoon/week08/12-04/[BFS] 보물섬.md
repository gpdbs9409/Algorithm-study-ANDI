[백준 2589번 보물섬](https://www.acmicpc.net/problem/2589) · 골드 5

## 문제

지도에서 상하좌우로 이웃한 육지 사이만 오갈 수 있다. 서로 오갈 수 있는 두 육지 칸의 최단 이동 거리를 구했을 때, 그 거리가 가장 큰 쌍을 찾는다.

- **입력** — 첫 줄에 지도의 행과 열 개수가 주어진다. 이어서 육지 `L`과 바다 `W`로 이루어진 지도가 주어진다.
- **출력** — 가장 멀리 떨어진 두 육지 칸 사이의 최단 이동 거리.

## 예제

### 예제 1

**입력**

```text
5 7
WLLWWWL
LLLWLLL
LWLWLWW
LWLWLLL
WLLWLWW
```

**출력**

```text
8
```

## 답

```python
from collections import deque

Y,X=map(int,input().split())
loc= [list(input().rstrip()) for _ in range(Y)]
direction=[(0,1),(0,-1),(1,0),(-1,0)]


maxi=0
for y in range(Y):
    for x in range(X):
        if loc[y][x]=='L':
            #각 점마다 변수 초기화 ..

            dist = [[-1] * X for _ in range(Y)]

            q=deque()
            q.append([y,x])
            dist[y][x]=0

            # bfs로 탐색하면서 저장을 해준다.

            while q:
                ey,ex=q.popleft()

                for dy,dx in direction:
                    nx=ex+dx
                    ny=ey+dy

                    if 0<=nx<X and 0<=ny<Y and loc[ny][nx]=='L' and dist[ny][nx]==-1:

                        dist[ny][nx]=dist[ey][ex]+1
                        maxi=max(dist[ny][nx],maxi)
                        q.append([ny,nx])

print(maxi)
```
