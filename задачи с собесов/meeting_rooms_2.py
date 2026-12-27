def rooms(intervals):
    events = []

    for start, end in intervals:
        events.append((start, 1))
        events.append((end, -1))

    current = 0
    answer = 0

    for time, change in sorted(events):
        current += change
        answer = max(answer, current)

    return answer


print(rooms([
    [0, 30],
    [5, 10],
    [15, 20]
]))

print(rooms([
    [7, 10],
    [2, 4]
]))