str1="all silver tea cups."
str1=str1[0].upper()+str1[1:]
for i in range(len(str1)):
    if str1[i]==" " and str1[i+1]!=" ":
        str1=str1[:i+1]+str1[i+1].upper()+str1[i+2:]
print(str1)
########

str1="all silver tea cups.".split()
li=["all","silver","tea","cups."]
n_list=[]
for i in li:
    n_list+=[i.capitalize()]
str1=" ".join(n_list)
str2="".join(n_list)
print(str1)
print(str2)
############

str1=input("enter any sentance:").title()
print(str1)
#########

n=input().title().split()
n="_".join(n)
print(n)
########

n=input().title().split()
n="-".join(n)
print(n)

############


n=input().title().split()
n="".join(n)
m=n[0].lower()+n[1:]
print(n)
print(m)


#######to find no.of vowels in string

n=input().lower()
c=0
for i in n:
    if i=='a' or i=='e' or i=='i' or i=='o' or i=='u':
        c=c+1
print(c)

###############

n=input().lower()
c=0
for i in n:
    if i in "aeiou":
        c+=1
print(c)

##################

n=input().lower()
c=0
for i in n:
    if i not in "aeiou":
        c+=1
print(c)

###############

n=input()
new_str=""
for i in n:
    if i.isupper():
        new_str +=i.lower()
    else:
        new_str +=i.upper()
print(new_str)

