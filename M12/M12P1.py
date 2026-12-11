def display_names(names):
    for i in range(len(names)):
        print(names[i])

def display_reverse(names):
    i = len(names) - 1
    while i >= 0:
        print(names[i])
        i = i - 1

names = ["Adams", "Baker", "Clark", "Davis", "Evans", "Foster", "Green", "Harris", "Irwin", "Jones"]

print("Names:")
display_names(names)

print()
print("Names in reverse order:")
display_reverse(names)
