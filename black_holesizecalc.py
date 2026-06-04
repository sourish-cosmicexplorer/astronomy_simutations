G=6.67e-11
C=3e8
SOLAR_MASS=2e30

print('===============================')
print('COSMIC BLACK  HOLE COMMPRESSOR')
print('===============================')

know_mass=str(input("do you know the mass of the body?(y/n)"))

match know_mass:
    case 'y':
        mass=float(input("enter mass"))
    case 'n':
        density=float(input('enter density'))
        volume=float(input('enter volume'))
        mass = density*volume
    case default:
        print('invalid')
       

radius_meters=(2*G*mass)/(C**2)

print('=============RESULTS==============')
print('to turn this object into a black hole,you')
print("must compress its entire mass down to a radius of:")

  

if radius_meters < 1e-6:
    
    print(f" {radius_meters:.4e} meters (Smaller than an atom!)")
elif radius_meters < 0.001:
    print(f" {radius_meters * 1000:.4f} millimeters")
elif radius_meters < 1.0:
    print(f" {radius_meters * 100:.2f} centimeters")
else:
    print(f" {radius_meters / 1000:.2f} kilometers")

print("\n--- LIFESPAN PREDICTION ---")
if mass >= SOLAR_MASS:
    print("Status: This black hole will last a LONG time.")
    print("It has more mass than a star, meaning it will outlive the planets")
    print("and exist for trillions of years.")
elif mass >= 1e11:
    print("Status: This black hole will last a moderate amount of time.")
    print("It will survive for years or centuries before slowly fading away.")
else:
    print("Status: This black hole will only last a FEW SECONDS (or less!)")
    print("Because its mass is too small, Hawking radiation will cause it")
    print("to instantly explode and vanish into a flash of light.")
print("=========================================")
