def display_names(names, scores):
    for i in range(len(names)):
        print(f"{names[i]}: {scores[i]}")

def display_reverse(names, scores):
    i = len(names) - 1
    while i >= 0:
        print(f"{names[i]}: {scores[i]}")
        i = i - 1

names = ["Adams", "Baker", "Clark", "Davis", "Evans", "Foster", "Green", "Harris", "Irwin", "Jones"]
scores = [88, 92, 75, 64, 99, 81, 70, 85, 58, 93]

print("Names and scores:")
display_names(names, scores)

print()
print("Names and scores in reverse order:")
display_reverse(names, scores)
