#Calculator Class
class Calculator():
         def __init__(self,num1,num2):
                 try:
                      self.num1=float(num1)
                      self.num2=float(num2)
                 except (ValueError,TypeError):
                     raise ValueError("Error! Both input should be numeric")
        
         def add(self):
                return self.num1+self.num2
         
         def sub(self):
                return self.num1-self.num2
         
         def mul(self):
                return self.num1*self.num2
         
         def div(self):
                try:
                     return self.num1/self.num2
                except ZeroDivisionError:
                     raise ZeroDivisionError("Error! Cannot divide by 0")
              
#Main Code
try:
     num1=input("Enter first num:")    
     num2=input("Enter second num:")
     cal= Calculator(num1,num2)
     ope= int(input("""
     1.Addition
     2.Subtraction
     3.Multiplication
     4.Division
     Enter Operation No:"""))
     
     if ope==1:
         print(f"Addition: {cal.add()}")
     elif ope==2:
         print(f"Subtraction: {cal.sub()}")
     elif ope==3:
         print(f"Multiplication: {cal.mul()}")
     elif ope==4:
         print(f"Division: {cal.div()}")
     else:
         print("Invalid Operation! Enter correct operation!")
         
except ValueError as e:
         print(e)
                     
except ZeroDivisionError as e:
     print(e)
