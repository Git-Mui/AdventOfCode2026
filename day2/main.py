input = open("input.txt").read().strip()
test = open("test_input.txt").read().strip()

position = {color: i for i, color in enumerate("roygbv")}

current = 0
total = 0

for color in input:
    destination = (position[color] - current) % 6 or 6
    total += destination
    current = position[color]

print(total)

part2: int = len(input * 6) - 5

print(part2)
