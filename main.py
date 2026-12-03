numbers = [1, 2, 3, 4, 5, 6, 7, 8]
def batch_generator(iterable, size):
    for i in range(0, len(iterable), size):
        yield iterable[i:i + size]
for batch in batch_generator(numbers, 3):
    print(batch)