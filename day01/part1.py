count = dict()

with open("data") as f:
    for x in f:
        key = int(x)
        value = count.get(key)
        if value == None:
            count[key] = 1
        else:
            count[key] = value + 1

i = 0
result = 1

for k, v in reversed(sorted(count.items(), key=lambda item: item[1])):
    if i < 3:
        result = result * k
        i = i + 1
    else:
        break

print(result)