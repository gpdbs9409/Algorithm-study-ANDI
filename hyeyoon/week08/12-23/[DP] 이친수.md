[백준 2193번 이친수](https://www.acmicpc.net/problem/2193) · 실버 3

## 문제

`0`과 `1`로 표현하는 수 중 첫 자리가 `1`이고, `1`이 연속해서 등장하지 않는 수를 이친수라고 한다.

- **입력** — 첫 줄에 자릿수 `N`이 주어진다.
- **출력** — `N`자리 이친수의 개수.

## 예제

### 예제 1

**입력**

```text
3
```

**출력**

```text
2
```

## 답

```python
n = int(input())
dp = [[0] * 2 for _ in range(n)]
dp[0][1] = 1

for i in range(1, n):
    dp[i][0] = dp[i-1][0] + dp[i-1][1]
    dp[i][1] = dp[i-1][0]

print(sum(dp[n-1]))
```
