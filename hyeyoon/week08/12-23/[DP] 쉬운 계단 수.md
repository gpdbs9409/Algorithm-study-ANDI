[백준 10844번 쉬운 계단 수](https://www.acmicpc.net/problem/10844) · 실버 1

## 문제

서로 이웃한 두 자리 숫자의 차이가 항상 1인 수를 계단 수라고 한다. 첫 자리는 0이 될 수 없다.

- **입력** — 첫 줄에 자릿수 `N`이 주어진다.
- **출력** — `N`자리 계단 수의 개수를 `1,000,000,000`으로 나눈 나머지.

## 예제

### 예제 1

**입력**

```text
1
```

**출력**

```text
9
```

### 예제 2

**입력**

```text
2
```

**출력**

```text
17
```

## 답

```python
n = int(input())
mod = 1000000000

dp = [[0] * 10 for i in range(101)]

for i in range(1, 10):
    dp[1][i] = 1

for i in range(2, n + 1):
    for j in range(10):
        if j == 0:
            dp[i][j] = dp[i-1][j+1]
        elif j == 9:
            dp[i][j] = dp[i-1][j-1]
        else:
            dp[i][j] = dp[i-1][j-1] + dp[i-1][j+1]

total = 0

for i in range(10):
    total = (total + dp[n][i]) % mod

print(total)
```
