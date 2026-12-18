import sys
# import os
# from collections import Counter, defaultdict, deque
# from heapq import heappop, heappush
# from math import gcd, lcm, inf
# from random import getrandbits

# Increase recursion depth for DFS/graphs
#sys.setrecursionlimit(300000)

# Fast I/O
input = sys.stdin.readline

def inp():
    return int(input())
    
def inplt():
    return list(map(int, input().split()))

def inpvr():
    return map(int, input().split())
    
def inpstr():
    return input().strip()
    
def inpchars():
    return list(input().strip())

# Optional: Anti-hash wrapper for dicts/sets on Codeforces
# RD = getrandbits(32)
# class Wrapper(int):
#     def __hash__(self):
#         return super().__hash__() ^ RD

pos_inf = float('inf')
neg_inf = float('-inf')


def solve():
    n, x = inpvr()
    arr = inplt()

    if arr[0] > x:
        arr.insert(1, x)
    elif arr[0] < x:
        arr.insert(0, x)
    else:
        p = 0
        while p < n and arr[p] == x :
            p += 1
        arr.insert(p+1, x)

    print(arr)
    s = arr[0]
    m = arr[0]
    out = []
    for i in range(1,len(arr)):
        m = max(m, arr[i])
        s += m
        out.append(s)

    print(*out)

    
    # Example output usage:
    # out.append(str(ans))

def main():
    # Toggle between single and multiple test cases
    t = inp()
    #t = 1
    
    for _ in range(t):
        solve()
        
    # Print all buffered output at once
    #if out:
    #    sys.stdout.write('\n'.join(out) + '\n')
    
    
if __name__ == "__main__":
    main()