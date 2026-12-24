[백준 15650번 N과 M (2)](https://www.acmicpc.net/problem/15650) · 실버 3

## 문제

`1`부터 `N`까지의 자연수 중 서로 다른 `M`개를 고른다. 고른 수는 오름차순으로 나열한다.

- **입력** — 첫 줄에 `N`과 `M`이 주어진다.
- **출력** — 가능한 모든 수열을 사전순으로 한 줄에 하나씩 출력한다.

## 예제

### 예제 1

**입력**

```text
3 1
```

**출력**

```text
1
2
3
```

### 예제 2

**입력**

```text
4 2
```

**출력**

```text
1 2
1 3
1 4
2 3
2 4
3 4
```

### 예제 3

**입력**

```text
4 4
```

**출력**

```text
1 2 3 4
```

## 답

```python
n,m=map(int,input().split())

arr=[]
answer=[]


def dfs(arr):
    #종료조건

    if len(arr)==m:
        print(*arr)
        return

    for i in range(1,n+1):
        if i not in arr:
            if (arr and i>arr[-1]) or not arr :

                arr.append(i)
                dfs(arr)
                arr.pop()

# 1 2 3 4 5
dfs([])
```
