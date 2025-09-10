import random
def dice_roll(sides):
    return random.randint(1, sides)

sides = int(input("Enter the number of sides:"))
while True:
      result = dice_roll(sides)
      print(f"rolled:{result}")
      if result == sides:
          break

