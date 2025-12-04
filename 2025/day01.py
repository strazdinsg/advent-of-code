START_POS=50

pos=START_POS
hit_count = 0
zero_crossings = 0

for line in open ('input01.txt', 'r'):
    if not line:
        break
    direction, steps = line[0], int(line[1:])
    if direction == 'L':
        next_pos = pos - steps
        while next_pos < 0:
            next_pos += 100
            zero_crossings += 1
    elif direction == 'R':
        next_pos = pos + steps
        while next_pos > 99:
            next_pos -= 100
            zero_crossings += 1
    else:
        print(f"Wrong direction: {direction}")
        exit(1)
    pos = next_pos
    if pos == 0:
        hit_count += 1

print(f"Hit count: {hit_count}")
print(f"Zero crossings: {zero_crossings}")
