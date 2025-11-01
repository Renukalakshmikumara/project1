#ASSIGNMENT OPERATOR
#+=,-=,*=,/=,//=,%=
a=40
a=a+5
print(a)
print(a-4)
print(a*2)
a=1234
print(a%10)
print(a%100)
print(a%1000)
a=a//10
print(a)
a=a//10
print(a)
a=a//10
print(a)
a=[1,2,3,4]
#a=a+5 get error
a=a+[5]
print(a)
a=a+[420]
print(a)
#COMPARISON OPERATOR
#>=,<=,>,<,==,!=
print(ord('a'))
print(ord('A'))
print(ord('0'))
print(ord('z'))
print(ord('Z'))
print(ord('3'))
print(ord('*'))
print(chr(97))
print(chr(65))
print('abcd'>'ABCD')
print('aBcd'>'Abcd')
#print('1234'>4567)we get error coz of different data type
print('1234'>'4567')
#print([4,5,6]>['1',2,3])
print(['4',5,6]>['1',2,3])
print('abcd'=='abcd')
print('abcd'>='abcd')
print('sam'>'jam')
print([4,5,6]>[1,2,3])
#print((8,9,6)>('5',4,1))get error coz of different data type
print(('8',9,6)>('5',4,1))
print((8,9,6)>(1,2,3))
print({3,5,1}>{8,5,3})
print({3,5,1}>{5})
print({5,3,7}<{1,3,5,7})
print({4,5,6}=={4,5,6})
#print({'a':40}>{'a':50}) we get error
print({'a':40}=={'a':50})
print({'a':40}!={'a':50})
num=9
print(-9<=num<=9)
s='a'
print(97<=ord(s)<=122)
print('a'<='s'<='z')
print('A'<='S'<='Z')
print('A'<='n'<='Z')
#LOGICAL OPERATORS
a=6
b=40
#and get error
print(a<10 and b>20)
print(a>10 and b>20)
#print(d<3)get error d is not defined
print(a>10 and d<3)
#print(a<10 and d<3)we get error name 'd' is not defined
print(6>4 and 5<7)
print(5 and 0)
print(4>6 and 5<7)
print(5 and 7)
print(0.0 and 420)
print([] and {})
a=5
b=20
print(a>2 and b<30)
print(0 and 420)
#print(a>3 and c==a) get error c is not defined
#OR OPERATOR
a=5
b=20
print(a>2 or b<30)
print(7 or 420)
print(0 or 420)
#print(a<3 or c==a)
print(a<3 or b<30)
print([] or 'a')
#NOT OPERATOR
print(not True)
print(not False)
a=5
print(not a>5)
print(not a>2)
print(not(a>2 and 6<10))
print(not 20)
print(not [])
##MEMBERSHIP OPERATOR
s="Hello World"
print('e'in s)
print('w'in s)
print('World' in s)
print('wodlr' in s)
print('' in s)
print(s)
print('e' not in s)
print('5' not in s)
# print('5' in not s) get syntax error
l=[24,420,'abcd',[44,55,66]]
print(420 in l)
print('a' in l)
print('abcd' in l)
print(l[2])
print('a' in l[2])
print('m' in l[2])
print('m' not in l)
s={5,1,'a','good',False}
print(1 in s)
print(24 not in s)
d={'a':234,24:'hello'}
print('a' in d)
print(234 in d)
print(234 not in d)









