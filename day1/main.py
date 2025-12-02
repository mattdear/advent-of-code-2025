pointer = 50
zeros = 0

with open("input.txt", "r") as file:
    for line in file:
        direction = line[0]
        change = int(line[1:].strip("\n"))
        if direction == "L":
            newStart = pointer - change
            if newStart != 0 and newStart < 0:
                pointer = newStart % 100
            else:
                pointer = newStart
        else:
            newStart = pointer + change
            if newStart != 0 and newStart > 99:
                pointer = newStart % 100
            else:
                pointer = newStart

        if pointer == 0:
            zeros += 1
    print(zeros)
