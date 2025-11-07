lis=[21,52,761,83,124,63,1]
print(lis[1])
print(lis[1:5])
lis.reverse()
print(lis)
lis.append(10)
print(lis)

for i in lis:
    print(i)

print("")

li=[]
s=0
n=int(input("enter a number: "))
print("enter",n,"numbers")
for j in range(0,n):
    a=int(input("|"))
    s+=a
    li.append(a)
print("list is:",li)
print("sum of list is:",s)