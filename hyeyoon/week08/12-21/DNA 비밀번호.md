[백준 12891번 DNA 비밀번호](https://www.acmicpc.net/problem/12891)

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
