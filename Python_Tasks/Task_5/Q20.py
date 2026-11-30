# Q23. Piling Up!
# HackerRank: https://www.hackerrank.com/challenges/piling-up/problem

T = int(input())
for _ in range(T):
    n = int(input())
    blocks = list(map(int, input().split()))
    top = max(blocks[0], blocks[-1])
    left = 0
    right = n - 1
    while left <= right:
        if blocks[left] >= blocks[right]:
            if blocks[left] <= top:
                top = blocks[left]
                left += 1
            else:
                print("No")
                break
        else:
            if blocks[right] <= top:
                top = blocks[right]
                right -= 1
            else:
                print("No")
                break
    else:
        print("Yes")
