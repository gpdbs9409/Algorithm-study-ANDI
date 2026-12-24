[백준 2579번 계단 오르기](https://www.acmicpc.net/problem/2579) · 실버 3

## 문제

계단 아래에서 출발해 한 번에 한 칸 또는 두 칸을 올라간다. 밟은 계단의 점수를 얻지만, 연속된 세 계단을 모두 밟을 수는 없다. 출발점은 이 규칙에 포함되지 않으며, 마지막 계단은 반드시 밟아야 한다.

- **입력** — 첫 줄에 계단 수가 주어진다. 이후 각 계단의 점수가 아래에서부터 한 줄에 하나씩 주어진다.
- **출력** — 얻을 수 있는 점수의 최댓값.

## 답

```python
n = int(input())
scores = [int(input()) for _ in range(n)]

dp = [0] * n
dp[0] = scores[0]

if n >= 2:
    dp[1] = sum(scores[:2])
if n >= 3:
    dp[2] = max(scores[0], scores[1]) + scores[2]

for i in range(3, n):
    dp[i] = max(dp[i-2] + scores[i], dp[i-3] + scores[i] + scores[i-1])

print(dp[n-1])
```
