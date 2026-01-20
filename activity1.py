test_dict = {'Codingal': 3, 'is': 2, 'best': 2, 'for': 2, 'Coding': 1}
target_value = int(input("Enter the value to check its frequency: "))
frequency = 0
keys = list(test_dict.keys())
i = 0
while i < len(keys):
    key = keys[i]
    if test_dict[key] == target_value:
        frequency = frequency + 1
    i = i + 1
print("Frequency:", frequency)