[백준 10871번 X보다 작은 수](https://www.acmicpc.net/problem/10871) · 브론즈 5

## 문제

`N`개의 정수 중 `X`보다 작은 수를 입력받은 순서대로 골라낸다.

- **입력** — 첫 줄에 `N`과 `X`가 주어진다. 둘째 줄에 수열의 원소 `N`개가 주어진다.
- **출력** — 조건에 맞는 수를 공백으로 구분해 출력한다.

## 예제

### 예제 1

**입력**

```text
10 5
1 10 4 9 2 3 8 5 7 6
```

**출력**

```text
1 4 2 3
```

## 답

```python
n,m=map(int,input().split())
arr=list(map(int,input().split()))
for i in range(n):
    if arr[i]<m:
        print(arr[i],end=' ')
```
