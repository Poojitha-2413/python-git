'''n=int(input())
for i in range(1,11):
    print(n,i,n*i)'''


'''n=int(input())
for i in range(1,11):
    print(n,"*",i,"=",n*i)'''

'''n=int(input())
for i in range(1,11):
    print(f"{n}*{i}={n*i}")'''

'''n=int(input())
upto=int(input())
for i in range(upto):
    print(f"{n}*{i}={n*i}")'''



'''n=int(input())
upto=int(input())
for i in range(1,upto+1):
    print(f"{n}*{i}={n*i}")'''

'''n=int(input())
upto=int(input())
for i in range(1,upto+1):
    print(f"{n}*{i}={n*i}")
    if i%10==0:
        print()'''


'''for i in range(ord("A"),ord("Z")+1):
    print(chr(i),end=" ")'''
    
'''for i in range(ord("a"),ord("z")+1):
    print(chr(i),end=" ")'''

'''for i in range(90,64,-1):
    print(chr(i),end=" ")'''


'''for i in range(122,95,-1):
    print(chr(i),end=" ")'''

'''start=65
while start<91:
    print(chr(start),end=" ")
    start+=1
print()'''

'''start=90
while start>=65:
    print(chr(start),end=" ")
    start-=1'''

'''x="DeVeloPErS"
for i in x:
    if i.isupper():
        print(i,end="")'''
        
'''x="DeVeloPErS"
for i in x:
    if i.islower():
        print(i,end="")'''

'''x="DeVeloPErS"
for i in x:
    if i.islower():
        print(i.upper(),end=" ")
    if i.isupper():
        print(i.lower(),end=" ")'''

'''string="DeVeloPErS"
i=0
while i<len(string):
    if string[i].islower():
        print(string[i].upper(),end=" ")
    else:
        print(string[i].lower(),end=" ")
    i+=1'''

#reverse a word

'''x="coder"
start=len(x)-1
while start>=0:
    print(x[start],end="")
    start-=1'''

'''x="coder"
for i in range(len(x)-1,-1,-1):
    print(x[i],end="")'''


'''w="madam"
temp=w
rev=[]

i=len(temp)-1
while i>-1:
    rev.append(temp[i])
    i-=1

final="".join(rev)
if final==w:
    print("palindrome")
else:
    print("not palindrome")'''


'''w="hello"
temp=w
rev=[]

i=len(temp)-1
while i>-1:
    rev.append(temp[i])
    i-=1

final="".join(rev)
if final==w:
    print("palindrome")
else:
    print("not palindrome")'''

#using for loop
'''w = "hello"
temp = w
rev = []
for i in range(len(temp)-1, -1, -1):
    rev.append(temp[i])
final = "".join(rev)
if final == w:
    print("palindrome")
else:
    print("not palindrome")'''

#task
'''
a="codegnan"
print vowels count and consonants count'''

'''
a=[10,20,30,40,50,60]
even number sum(without sum)

even index,odd value

odd index,even value

str=""
print how many letters,numbers'''

#even index odd value
'''a=[10,20,30,40,50,60]
for i in range(len(a)):
    if i%2==0 and a[i]%2!=0:
        print(a[i])'''

#odd index even value  
'''a=[10,20,30,40,50,60]
for i in range(len(a)):
    if i%2!=0 and a[i]%2==0:
        print(a[i])'''

#even number sum without using sum

'''a=[10,20,30,40,50,60]
b=0
for i in a:
    if i%2==0:
        b+=i
print(b)'''


#print how many letters,numbers

'''a="poojitha"
letters=0
numbers=0
for i in a:
    if i.isalpha():
        letters+=1
    if i.isdigit():
        numbers+=1
print("letters:",letters)
print("numbers:",numbers)'''



'''a="poojitha@2413"
letters=0
numbers=0
for i in a:
    if i.isalpha():
        letters+=1
    if i.isdigit():
        numbers+=1
print("letters:",letters)
print("numbers:",numbers)'''

#count vowels and consonants

'''a="codegnan"
vowels=a.count("a")+a.count("e")+a.count("i")+a.count("o")+a.count("u")
consonants=len(a)- vowels
print("vowels",vowels)
print("consonants",consonants)'''

#work

'''n=list(map(int,input().split()))
print(n)'''

        
'''s=set(input().split())
print(s)'''


'''s=tuple(input().split())
print(s)'''

'''n=eval(input())   #eval:in user input we give exact data whatever we want
print(n)'''


'''n=4
d={}
for i in range(n):
    name=input("enter name:")
    marks=int(input("enter marks:"))
    d[name]=marks
print(d)'''

'''n=4
d={}
for i in range(n):
    print(f"you are sending{i+1}record:")
    name=input("enter name:")
    marks=int(input("enter marks:"))
    d[name]=marks
print(d)'''


'''d={"john":2345,"rohan":3456,"balayya":654}
for i in d:
    print(i,d[i])'''


'''d={"john":2345,"rohan":3456,"balayya":654}
for i in d:
    if i.endswith("n"):
        print(i)'''

'''d={"john":2345,"rohan":3456,"balayya":654}
for key,values in d.items():
    print(key,values)'''

'''d={"john":2345,"rohan":3456,"balayya":654}
for key,values in d.items():
    if len(key)>4:
        print(key)'''


#d={"shashi":2345,"poojitha":3456,"teja":654}
   # if len(key)>4:
      #  key.popitems()
     #   print(key,values)

# find frequency s="codegnan"
#{"c":1,"o"1,"d":1,"e":1,"g":1,"n":2,"a":1} o/p

s = "codegnan"
freq = {}
for i in s:
    if i in freq:
        freq[i] += 1
    else:
        freq[i] = 1
print(freq)
