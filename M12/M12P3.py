def display_highest(names, scores):
    high_var = 0
    high_index = 0
    for i in range(len(scores)):
        if scores[i] > high_var:
            high_var = scores[i]
            high_index = i
    print(f"Highest score: {names[high_index]} {high_var}")

def display_lowest(names, scores):
    low_var = 999
    low_index = 0
    for i in range(len(scores)):
        if scores[i] < low_var:
            low_var = scores[i]
            low_index = i
    print(f"Lowest score: {names[low_index]} {low_var}")

names = []
scores = []

file = open("scores.txt", "r")

for line in file:
    names.append(line.strip())
    scores.append(int(file.readline()))

file.close()

display_highest(names, scores)
display_lowest(names, scores)
