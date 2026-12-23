class Employe:
	def __init__(self, name, salary, eid):
		self.name=name
		self.salary=salary
		self.eid=eid
		
	def display(self):
		print(self.name)
		print(self.salary)
		print(self.eid)
		
E1=Employe( 'ravi', 200000, 101)
E2=Employe('padma', 400000, 102)
E1.display()
E2.display()

'''
Write  a  program  to  determine  total , average  and  grade  of  a  student
Inputs  are  Roll Number , Stud  Name , Marks  of  3  subjects  and  Gender


class   Student:
	def   get(self):
		self.roll_number=eval(input("enter roll_number:"))
		self.student_name=input("enter student_name:")
		self.gender=input("enter gender(m/f):")
		self.m1=eval(input("enter  subject1:"))
		self.m2=eval(input("enter subject2:"))
		self.m3=eval(input("enter subject3:"))
	def   compute(self):
		self.total=self.m1+self.m2+self.m3
		self.average=self.total/3
		if  self.average < 40:
			self.grade="fail"
		elif self.average >= 70:
			self.grade='Distinction'
		elif self.average  >= 60:
			self.grade='First  class'
		elif self.average >= 50:
			self.grade='Second  class'
		else:
			self.grade='Third  class'
	def  disp(self):
		print("roll_number:", self.roll_number)
		print("student_name:", self.student_name)
		print("gender:", self.gender)
		print("total marks:", self.total)
		print("average:", round(self.average, 2))
		print("grade:", self.grade)
	def   __str__(self):
		return (str(self.roll_number) + "\t" +
                self.student_name + "\t" +
                self.gender + "\t" +
                str(self.total) + "\t" +
                str(round(self.average, 2)) + "\t" + self.grade)
		#All  the   values  of  object  in  the  form  of  string
#End  of  the  class
S1=Student()
S1.get()
S1.compute()
S1.disp()
print(S1)
'''
class  date:
	def   disp(self):
		print('dd : ' , self . dd)
		print('mm : ' , self . mm)
		print('yy : ' , self . yy)
	def  _str_(self):
		return  F'{self . dd}-{self . mm}-{self . yy}'		
#end of the class
a = date()
a . dd = 15
a . mm = 8
a . yy = 1947
a . disp()
#print(a)  #  Error
print(a . _str_()) 
#print(a . _dict_)

class   c1:
	def  _str_(self):
			return  '25'
class   c2:
	def  _str_(self):
			return   35
class   c3:
	def  _str_(self):
			print('Hyd')
class   c4:
	def  _str_(self , x):
			return   F'{x}'
#end of the class
a = c1()
b = c2()
c = c3()
d = c4()
print(a)
print(b)
print(c)
print(d)
print(b . _str_())
print(c . _str_())
print(d . _str_(50))