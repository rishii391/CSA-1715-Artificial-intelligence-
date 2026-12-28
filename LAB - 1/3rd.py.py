a,b=0,0
while a!=2:
    if a==0:
        a=4
    elif b<3:
        x=min(a,3-b)
        a-=x
        b+=x
    else:
        b=0
    print(a,b)
print("Goal Reached")

#output

4 0
1 3
1 0
0 1
4 1
2 3
Goal Reached
