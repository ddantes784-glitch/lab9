data = {
    "apple": 1,
    "banana": 2,
    "orange": 3
}
result = {value: [] for value in data.values()}
for key, value in data.items():
    result[value].append(key)
print(result)