# A1,B2,C4,D5,E6,F7,G8,H9
#out put 
#list1 = a,c,e,g
#list2 = b,d,f,h
alphabets_ = ['a','b','c','d','e','f','g','h']
l1 =[]
l2 =[]
a=0
while a<len(alphabets_):
    if a%2 == 0:
        l1.append(alphabets_[a])
    else:
        l2.append(alphabets_[a])
    a=a+1

print(l1)
print(l2)