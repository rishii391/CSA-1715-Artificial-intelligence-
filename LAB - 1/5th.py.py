from collections import deque

q=deque([(3,3,1)])
seen=set()

while q:
    m,c,b=q.popleft()
    if (m,c,b) in seen:
        continue
    seen.add((m,c,b))
    print(m,c,b)

    if (m,c,b)==(0,0,0):
        print("Goal Reached")
        break

    for x,y in [(1,0),(2,0),(0,1),(0,2),(1,1)]:
        a=m-x if b else m+x
        d=c-y if b else c+y
        if 0<=a<=3 and 0<=d<=3 and (a==0 or a>=d) and (a==3 or 3-a>=3-d):
            q.append((a,d,1-b))

#output
3 3 1
3 2 0
3 1 0
2 2 0
3 2 1
3 0 0
3 1 1
1 1 0
2 2 1
0 2 0
0 3 1
0 1 0
1 1 1
0 2 1
0 0 0
Goal Reached
