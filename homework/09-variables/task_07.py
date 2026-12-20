n = int(input())

for i in range(n):
    line = input()
    time_part, room_part = line.split(" ")
    start, end = time_part.split("-")
    print(room_part + ": начало " + start + ", конец " + end)