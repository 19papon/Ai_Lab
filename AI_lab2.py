## Ans to the question no 1
team1 = [1, 2, 4, 5, 1, 2]
team2 = [5, 5, 2, 2, 5, 2, 3]

matches = min(len(team1), len(team2))

team1_wins = 0
team2_wins = 0 

for i in range(matches):
    if team1[i] > team2[i]:
        team1_wins += 1
    elif team2[i] > team1[i]:
        team2_wins += 1

if team1_wins < team2_wins:
    print("Team 1 lost the series.")
else:
    print("Team 1 did not lose the series.")


### ans to the question no -2
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def set_sides(self, width=None, height=None):
        if width is not None:
            self.width = width
        if height is not None:
            self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def __str__(self):
        return "Rectangle(width={self.width}, height={self.height}"


rect = Rectangle(5, 3)
print("Initially:", rect)
print("Area:", rect.area())
print("Perimeter:", rect.perimeter())

rect.set_sides(width=8, height=6)
print("\nAfter changing two sides:")
print("Now:", rect)
print("Area:", rect.area())
print("Perimeter:", rect.perimeter())




### ans to the question no 3
import math
x1, y1 = 1, 2
x2, y2 = 4, 6
dist = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
print(dist)



### ans to the question no 4
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

print("Factorial of 9:", factorial(9))




### ans to the question no 5
list1 = [5, 1, 9]
list2 = [8, 3]
list3 = [7, 2, 4, 6]

joined = list1 + list2 + list3
joined.sort()
print(joined)
