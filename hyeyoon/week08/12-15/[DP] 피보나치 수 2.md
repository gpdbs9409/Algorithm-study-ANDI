[백준 2748번 피보나치 수 2](https://www.acmicpc.net/problem/2748) · 브론즈 1

## 문제

피보나치 수열은 0번째가 0, 1번째가 1이고, 그다음 항은 바로 앞의 두 항을 더해서 만든다.

- **입력** — 첫 줄에 구하려는 항의 번호 `N`이 주어진다.
- **출력** — `N`번째 피보나치 수.

## 답

```python
n = int(input())


fib=[0]*100

fib[0]=0
fib[1]=1


for i in range(2,100):
    fib[i]=fib[i-1]+fib[i-2]

print(fib[n])
```
