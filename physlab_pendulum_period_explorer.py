import math
def period(length,g=9.81): return 2*math.pi*math.sqrt(length/g)
def main():
    for length in (0.25,0.5,1.0,2.0,4.0):
        print(f"Length {length} m: period {period(length):.2f} s on Earth")
    print(f"1 m pendulum: Moon {period(1,1.62):.2f} s, Mars {period(1,3.71):.2f} s, Jupiter {period(1,24.79):.2f} s")
    print(f"Seconds pendulum (2 s period) length: {9.81*(1/math.pi)**2:.3f} m")
    print("Period does not depend on bob mass or (small) swing angle.")
if __name__=="__main__": main()
