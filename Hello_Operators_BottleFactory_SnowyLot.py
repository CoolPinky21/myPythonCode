################################################################################
# 1.) Hello, Me!
# 
# Implement the following:
#   - A variable named 'first' and assign it a literal string containing your first name.
#   - A variable named 'last' and assign it a literal string containing your last name.
#   - Using these two variables print out "Hello first last".
#

# TODO: Your Code Down Below
first = "Ashley"
last = "Palmer"
print ("Hello", first, last)

################################################################################
# 2.) Operator Practice
# 
# Print out the result of each of the following equations:
#   p2_1: 'a' plus 'b' raised to the second power.
#   p2_2: 'b' plus 'c' all modulo by 'x'.
#   p2_3: The sum of 'a', 'b', and 'c' subtracted from 'x' divided by 'y'.
#   p2_4: The remainder (integer division) of x by y.
#   p2_5: The product of all the variables divided by the remainder of ('a' to the 'b' power) by 7.
# 
# Make sure to think of some values to test and make sure that your algorithms work!
# 

# Use these variables to control your algorithms.

# TODO: Your Code Down Below
a = 6
b = 5
c = 4
x = 3
y = 2
z = 1
p2_1 = a + (b**2)
p2_2 = (b + c) % x
p2_3 = (x / y) - (a + b + c)
p2_4 = x // y
p2_5 = (a * b * c * x * y * z) / ((a**b) // 7)
print("p2_1 =", p2_1)
print("p2_2 =", p2_2)
print("p2_3 =", p2_3)
print("p2_4 =", p2_4)
print("p2_5 =", p2_5)

################################################################################
# 3.) Bottle Factory
# 
# Implement the algorithm from Problem 3 of the Design Document.
#   For your inputs and outputs, create the following variables:
#       - `b` should be called 'bottlesPerHour'
#       - `r` should be called 'lbOfMaterial'
#       - `t` should be called 'numOfMinutes'
#       - The required ounces of material should be called 'ozOfMaterial'
#       - The produced number of bottles should be called 'numBottles'
#
# After you've implemented the algorithm, make sure that all three tests produce
# the expected outputs.
# 
#Calculates how many bottles are produced and how much material is consumed over a given run time
# TODO: Your Code Here
b = 1 # bottlesPerHour
r = 2 # lbOfMaterial
t = 3 # numOfMinutes
bottlesPerHour = b
lbOfMaterial = r
numOfMinutes = t

numBottles = (t/60) * b
hundredBottleSets = 1 + (numBottles // 100)
convertPounds = r * 16
ozOfMaterial = hundredBottleSets * convertPounds
print("For", bottlesPerHour, "bottles/hr,", lbOfMaterial, "lb/100-bottles, and running for", numOfMinutes, "minutes,")
print("    the factory produces", numBottles, "bottles and consumes", ozOfMaterial, "oz of material")

# These print statements will display your inputs and outputs.
# TODO: When you are ready, uncomment the next two lines.
# print("For", bottlesPerHour, "bottles/hr,", lbOfMaterial, "lb/100-bottles, and running for", numOfMinutes, "minutes,")
# print("    the factory produces", numBottles, "bottles and consumes", ozOfMaterial, "oz of material")

################################################################################
# 4.) Snowy Lot
# 
# Implement the algorithm from Problem 4 of the Design Document.
#   For your inputs and outputs, create the following variables:
#       - `l` should be called 'lotLengthFt'
#       - `s` should be called 'minutesPerIn'
#       - `t` should be called 'numHoursSnowed'
#       - The total volume of snow should be called 'cubicYdOfSnow'
# 
# Print out the final result with the message "The lot contains cubicYdOfSnow yd^3 of snow"
# 
# After you've implemented your algorithm, make sure to use your tests to verify
# that your algorithm produces the expected results.
# 
#Computes the total volume of snow accumulated on a square lot based on snowfall rate and duration
# TODO: Your Code Here
lotLengthFt = 12 #side length(feet)
minutesPerIn = 180 #minutes to snow an inch
numHoursSnowed = 9 #hours
convertYdPerHour = (1/minutesPerIn) * (1/12) * (1/3) * 60 #converted minutes per an inch
mult = numHoursSnowed * convertYdPerHour
convertYd = lotLengthFt * (1/3) #converted feet to yard
cubicYdOfSnow = (convertYd ** 2) * (mult)

print("The lot contains ", cubicYdOfSnow, "yd^3 of snow")