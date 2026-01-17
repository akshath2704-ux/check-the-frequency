test_dict = {'Codingal': 3, 'is': 2, 'best': 2, 'for': 2, 'Coding': 1}
print("Test Dictionary:", test_dict)
value = input("Enter the key to check its frequency (value): ")
frequency = test_dict.get(value, 0)
print(f"The frequency of '{value}' is: {frequency}")