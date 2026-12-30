#list inside list
'''a=[[5,10],[15,20],[25,30],[35,40]]
print(a[0]) #[5,10]
print(a[0][1]) #10'''

#list inside tuple
'''a=([5,10],[15,20])
print(a[0])  #[5,10]
print(a[1][1])  #20'''

#list inside set
'''a={[5,10],[15,20]}
print(a[0])'''


#list inside dictionary
'''d={101:["poojitha",500],102:["shashi",540]}
print(d[101][0])
print(d[102][1])
print(d[102][0])'''

#tuple inside list
'''a=[(5,10),(15,20)]
print(a[0])
print(a[1][0])'''

#tuple inside tuple
'''a=((5,10),(15,20),(25,30),(35,40))
print(a[0])
print(a[1])
print(a[0][1])
print(a[1][0])'''

#tuple inside set
'''a={(5,10),(15,20),(25,30),(35,40)}
print(a)
print(a[1][0])
print(a[2][1])'''

'''x=[1,2,3]
print(id(x[0]))
print(id(x[1]))'''


'''print(ord("A"))'''


'''for i in range(25):
    print(i)'''

'''for i in range(24):
    print(i,end=",")'''

'''for i in range(50,0,-2):
    print(i,end=" ")'''


'''x=[1,2,3,4,5]
for i in range(1,6):
    if i%2==0:
        print([i])'''

'''x=[1,2,3,4,7,9,8]
b=[]
for i in range(len(x)):
    if i%2==0 and x[i]%2!=0:
        b.append(x[i])
print(b)'''

x = [1, 2, 3, 4, 7, 9, 8]
b = []
for i in range(len(x)):
    if i%2==0 and i%2!=0:
        b.append(i)
print(b[::-1])
