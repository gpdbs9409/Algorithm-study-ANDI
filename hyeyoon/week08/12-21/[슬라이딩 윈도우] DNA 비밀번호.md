[백준 12891번 DNA 비밀번호](https://www.acmicpc.net/problem/12891) · 실버 2

## 문제

`A`, `C`, `G`, `T`로 이루어진 문자열에서 길이가 `P`인 연속 구간을 고른다. 각 문자의 개수가 주어진 최소 개수 이상이어야 유효하며, 같은 문자열이더라도 시작 위치가 다르면 각각 센다.

- **입력** — 첫 줄에 전체 길이 `S`와 구간 길이 `P`가 주어진다. 둘째 줄에 문자열이, 셋째 줄에 `A`, `C`, `G`, `T`의 최소 개수가 그 순서대로 주어진다.
- **출력** — 네 조건을 모두 만족하는 구간의 개수.

## 예제

### 예제 1

**입력**

```text
9 8
CCTGGATTG
2 0 1 1
```

**출력**

```text
0
```

### 예제 2

**입력**

```text
4 2
GATA
1 0 0 1
```

**출력**

```text
2
```

## 답

```python
s, p = map(int, input().split())
DNA = input().strip()
include = list(map(int, input().split()))

answer = 0

count_A, count_C, count_G, count_T = include
part_DNA = DNA[:p]
A = part_DNA.count('A')
C = part_DNA.count('C')
G = part_DNA.count('G')
T = part_DNA.count('T')

if A >= count_A and C >= count_C and G >= count_G and T >= count_T:
    answer += 1

for start in range(s-p):
    start_char = DNA[start]
    end_char = DNA[start+p]

    if start_char == 'A':
        A -= 1
    elif start_char == 'C':
        C -= 1
    elif start_char == 'G':
        G -= 1
    elif start_char == 'T':
        T -= 1

    if end_char == 'A':
        A += 1
    elif end_char == 'C':
        C += 1
    elif end_char == 'G':
        G += 1
    elif end_char == 'T':
        T += 1

    if A >= count_A and C >= count_C and G >= count_G and T >= count_T:
        answer += 1

print(answer)
```
