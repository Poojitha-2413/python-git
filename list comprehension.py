a=["codegnan","python","course"]
#["CODEGNAN","PYTHON","COURSE"]
#print(a.upper())
'''b=str(a)
print(b.upper())'''

'''b=[]
for  i in a:
    b.append(i.upper())
print(b)'''

'''for i in a:
    print(i.upper(),end=" ")'''

'''b=[i.upper() for i in a]
print(b)'''


#task
'''a=["apple","banana","grapes"]
b=[i.title() for i in a]
print(b)'''

'''b=[i.capitalize() for i in a]
print(b)'''

a=[1,2,4,5,6,8,12,13]
'''b=[i*i for i in a]
print(b)'''

'''b=[i**2 for i in a]
print(b)'''

'''b=[pow(i,2) for i in a]
print(b)'''


#range(16)
'''a=[i for i in range(16)]
print(a)'''

'''a=[i for i in range(16) if i%2==0]
print(a)'''

'''a=[i for i in range(16) if i%2!=0]
print(a)'''

'''a=[i*i for i in range(16) if i%2==0]
print(a)'''


'''a=["banana","mango","grapes","kiwi","dragon","berry"]
b=[i for i in a if "a" in i]
print(b)

b=[i for i in a if "a" not in i]
print(b)'''


#no-elifusage in list comprehension

#if-else usage in list comprehension

'''a=[i*i if i%2==0 else i*5 for i in range(21)]
print(a)'''


a=[1,2,3,4,5]
b=[5,4,3,2,1]
#[6,6,6,6,6]

'''c=[a[i]+b[i] for i in range(len(a))]
print(c)'''

c=[a[i]+b[i] for i in range(5)]
print(c)
