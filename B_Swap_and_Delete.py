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
    arr = inpchars()
    c = [arr.count("0"), arr.count("1")]

    for i in arr:
        if i == "0":
            if c[1] == 0:
                break
            else:
                c[1] -= 1

        else: #i == 1
            if c[0] == 0:
                break
            else:
                c[0] -= 1

    print(sum(c))

    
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