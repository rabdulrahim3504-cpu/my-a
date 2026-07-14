# Program to check if a triangle is right-angled
angle1 = float(input("Enter first angle: "))
angle2 = float(input("Enter second angle: "))

# Calculate third angle
angle3 = 180 - (angle1 + angle2)

# Check if triangle is valid (sum of angles = 180 and all > 0)
if angle1 <= 0 or angle2 <= 0 or angle3 <= 0:
    print("Invalid triangle! All angles must be positive.")
elif angle1 + angle2 + angle3 != 180:
    print("Invalid triangle! Sum of angles must be 180°.")
else:
    # Check for right angle
    if angle1 == 90 or angle2 == 90 or angle3 == 90:
        print("The triangle is a RIGHT-ANGLED triangle.")
    else:
        print("The triangle is NOT a right-angled triangle.")