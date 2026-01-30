print("hello")
a = 10
b = 5
print(a-b)

print("hello , i am jivikaba")

#string
s ='hello'
print(type(a),s)



j='good moring'
print(type(a),j.split()) 

#j[-3]...j[9:10]..j[9:10].[::-1]..len(j),j[:]
#-----methods------

#capitalize()..title()..isalpha()..isnumeric()..islower()
#isspace()

ss=s.split('good')
print(ss) #(' ')
#n='have a nice day'
#ss=t.join(ss)
#print(ss)

#---store numbers and char 

li=[1,2,3,4,5,6,7,'k','p']
print(li)
li.append(2)
print(li.pop())
li.extend([11,12,13])
li.insert(15, 99)

student ={"name":"jivika","Age":19,"Mark":66,"college":"PKC"}
print(student)

#loops 
days ={"mon","tuse","wed","thu","fri","sat","sun"}
print(days)
print(type(days))
for i in days: #its like for(i(days)):
    print(i)

studentss={"jinal","mon","jivika"}#remove common things
ss=days.difference(studentss)
print(ss)

#satate=input("enter your state:(GJ,DL,OTHER)")
#age=int(input("Enter your age "))
#percentage=float(input("Enter percentage"))

#if percentage>80:
 #   print("you are selected")
#else:
 #   print("not selected bcz marks is else then 80")

  #  if age>18:                
   #     print("Eligible")
    #else:
     #   print("Not Eligible")

#----**python funcation**------
    
#def mulitiyply(o)
    #li=[]
#for h in o:
   # li.append(1,2*h)
  #  return li
#print(mulitiyply(100,200,300))

#******modules******* break your code into two part 
#embark account....git,gith hup ,lambda,pattern,string method,funcation today homework

#lambda git init
def x(a):
    return lambda a:a*b
sq=x(2)
cube=x(3)
print(sq(5))
print(cube(5))
    
#respostilty:name of project....

class vehicle:
    def_init_(self,m,c,nt)
    self.model=m
    self.color=c
    self.no_t=nt

    def display(self)
        print(self.mode)=m