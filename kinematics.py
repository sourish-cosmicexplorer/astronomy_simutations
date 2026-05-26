print("Welcome to rocket height clculator! i shall calculate how high your rocket shall fly till it comes crashing down!")
u=float(input("enter initial speed in m/s"))
v=0.0
a=-9.8
s=(v*v-u*u)/(2*a)
print("your rocket shall fly up to",s,"m")
