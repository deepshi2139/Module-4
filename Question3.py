d = {'banana': 3, 'apple': 1, 'cherry': 2}

# Sort by keys
sorted_keys = dict(sorted(d.items()))
print("Sorted by keys:", sorted_keys)

# Sort by values
sorted_values = dict(sorted(d.items(), key=lambda item: item[1]))
print("Sorted by values:", sorted_values)
