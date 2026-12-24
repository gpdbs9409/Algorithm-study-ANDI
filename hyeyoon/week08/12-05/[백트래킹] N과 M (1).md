[백준 15649번 N과 M (1)](https://www.acmicpc.net/problem/15649) · 실버 3

## 문제

`1`부터 `N`까지의 자연수 중 같은 수를 두 번 쓰지 않고 길이 `M`인 수열을 모두 만든다. 수를 고른 순서가 다르면 다른 수열이다.

- **입력** — 첫 줄에 `N`과 `M`이 주어진다.
- **출력** — 수열을 사전순으로 한 줄에 하나씩 출력한다.

## 답

```python
n,m=map(int,input().split())

def dfs(depth,arr):

    if depth==m:
        print(*arr)
        return

    for i in range(1,n+1):
        if i not in arr:
            arr.append(i)
            dfs(depth+1,arr)
            arr.pop()


dfs(0,[])
```
