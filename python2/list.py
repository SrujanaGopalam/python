l2=list(map(int,input().split()))
l2.sort()
print(l2)

########################

list_1=[3,6,5,7,9,8]
high=list_1[0]
for i in range(len(list_1)):
    if list_1[1]>high:
        high=list_1[1]
print(high)

list_1=[3,6,4,7,6,7,3]
first_sum=sum(list_1)
second_sum=sum(set(list_1))*2
res=second_sum-first_sum
print(res)


