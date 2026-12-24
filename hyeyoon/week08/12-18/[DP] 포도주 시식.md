[백준 2156번 포도주 시식](https://www.acmicpc.net/problem/2156) · 실버 1

## 문제

일렬로 놓인 포도주 잔 중 일부를 골라 마신다. 고른 잔은 전부 마셔야 하며, 서로 이웃한 세 잔을 모두 고를 수는 없다.

- **입력** — 첫 줄에 잔의 개수 `N`이 주어진다. 이어서 각 잔에 든 양이 순서대로 한 줄에 하나씩 주어진다.
- **출력** — 마실 수 있는 포도주 양의 최댓값.

## 예제

### 예제 1

**입력**

```text
6
6
10
13
9
8
1
```

**출력**

```text
33
```

## 답

```python
n = int(input())
wine = [int(input()) for _ in range(n)]

dp = [0] * n
dp[0] = wine[0]

if n >= 2:
    dp[1] = sum(wine[:2])
if n >= 3:
    dp[2] = max(wine[0] + wine[2], wine[1] + wine[2], wine[0] + wine[1])

for i in range(3, n):
    dp[i] = max(dp[i-3] + wine[i] + wine[i-1], dp[i-1], dp[i-2] + wine[i])

print(dp[n-1])
```
