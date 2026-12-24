[백준 2178번 미로 탐색](https://www.acmicpc.net/problem/2178) · 실버 1

## 문제

미로의 왼쪽 위에서 오른쪽 아래까지 이동한다. 상하좌우로 한 칸씩 움직일 수 있고, 값이 1인 칸만 지나갈 수 있다.

- **입력** — 첫 줄에 미로의 행과 열 개수가 주어진다. 다음 줄부터 각 행의 0과 1이 공백 없이 주어진다.
- **출력** — 시작 칸과 도착 칸을 포함해 지나가는 최소 칸 수.

## 예제

### 예제 1

**입력**

```text
4 6
101111
101010
101011
111011
```

**출력**

```text
15
```

### 예제 2

**입력**

```text
4 6
110110
110110
111111
111101
```

**출력**

```text
9
```

### 예제 3

**입력**

```text
2 25
1011101110111011101110111
1110111011101110111011101
```

**출력**

```text
38
```

### 예제 4

**입력**

```text
7 7
1011111
1110001
1000001
1000001
1000001
1000001
1111111
```

**출력**

```text
13
```

## 답

```python
from collections import deque


n,m=map(int,input().split())
graph=[list(map(int,input())) for _ in range(n)]
direction=[[0,1],[1,0],[0,-1],[-1,0]]

queue=deque()
queue.append([0,0])
dist=[[-1]*m for _ in range(n)]

dist[0][0]=1
cnt=0
while queue:

    y,x=queue.popleft()
    if (y,x)==(n-1,m-1):

        break

    for dy,dx in direction:
        ny=y+dy
        nx=x+dx

        if 0<=ny<n and 0<=nx<m and dist[ny][nx]==-1 and graph[ny][nx]==1:
            queue.append([ny,nx])
            dist[ny][nx]=dist[y][x]+1



print(dist[n-1][m-1])
```
