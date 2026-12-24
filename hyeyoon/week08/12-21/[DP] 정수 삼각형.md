[백준 1932번 정수 삼각형](https://www.acmicpc.net/problem/1932) · 실버 1

## 문제

숫자 삼각형의 꼭대기에서 출발해 맨 아래까지 내려간다. 각 칸에서 바로 아래층의 왼쪽 또는 오른쪽 대각선 칸으로 이동할 수 있다.

- **입력** — 첫 줄에 삼각형의 높이 `N`이 주어진다. 이어지는 `N`개 줄에는 위에서부터 각 층의 정수가 주어진다.
- **출력** — 한 경로에서 고른 수의 합 중 최댓값.

## 예제

### 예제 1

**입력**

```text
5
7
3 8
8 1 0
2 7 4 4
4 5 2 6 5
```

**출력**

```text
30
```

## 답

```python
n = int(input())
triangle = [list(map(int, input().split())) for _ in range(n)]

dp = [[0] * (i + 1) for i in range(n)]
dp[0][0] = triangle[0][0]

for i in range(1, n):
    for j in range(i + 1):
        if j == 0:
            dp[i][j] = dp[i-1][j] + triangle[i][j]
        elif j == i:
            dp[i][j] = dp[i-1][j-1] + triangle[i][j]
        else:
            dp[i][j] = max(dp[i-1][j-1], dp[i-1][j]) + triangle[i][j]

print(max(dp[n-1]))
```
