[백준 11724번 연결 요소의 개수](https://www.acmicpc.net/problem/11724) · 실버 2

## 문제

방향이 없는 그래프에서 경로로 서로 연결된 정점들을 한 묶음으로 센다. 간선이 없는 정점도 단독으로 한 묶음이다.

- **입력** — 첫 줄에 정점과 간선의 개수가 주어진다. 다음 줄부터 각 간선이 잇는 두 정점 번호가 주어진다.
- **출력** — 그래프의 연결 요소 개수.

## 예제

### 예제 1

**입력**

```text
6 5
1 2
2 5
5 1
3 4
4 6
```

**출력**

```text
2
```

### 예제 2

**입력**

```text
6 8
1 2
2 5
5 1
3 4
4 6
5 4
2 4
2 3
```

**출력**

```text
1
```

## 답

```python
import sys
sys.setrecursionlimit(10000)

n,m=map(int,input().split())
graph=[[] for _ in range(n+1)]
answer=0
visited = [False]*(n+1)
for _ in range(m):
    a,b=map(int,input().split())
    graph[a].append(b)
    graph[b].append(a)

def dfs(node):
    visited[node] = True
    for nxt in graph[node]:
        if visited[nxt]==False:

            dfs(nxt)
        else:
            continue

for i in range(1,n+1):
    if visited[i]==False:

        answer+=1
        dfs(i)

print(answer)
```
