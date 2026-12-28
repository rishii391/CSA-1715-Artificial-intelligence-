from collections import deque

start = (1,2,3,4,0,6,7,5,8)
goal = (1,2,3,4,5,6,7,8,0)

q = deque([start])
while q:
    s = q.popleft()
    if s == goal:
        print("Goal Reached")
        break
    i = s.index(0)
    for j in range(9):
        if abs(i//3-j//3)+abs(i%3-j%3)==1:
            a = list(s)
            a[i],a[j] = a[j],a[i]
            q.append(tuple(a))


#output
   Goal Reached         
