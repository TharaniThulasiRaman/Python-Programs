temp = [31, 29, 34, 36, 30]
lowest = temp[0]
for i in temp:
    if i < lowest:
        lowest = i
print("Coldest temperature:", lowest)
