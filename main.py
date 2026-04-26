# Write a program to reverse an array in groups of n.

list_length = int(input("Enter the list's length: "))
group_length = int(input("Enter the group's length: "))
lst = []

for i in range(list_length):
    element = input("Enter an element: ")
    lst.append(element)

# for j in range(group_length):
#     for k in range(j, j*group_length):
#         lst[j-1], lst[j] = lst[j], lst[j-1]


def reverse_in_groups(arr, n):
    length = len(arr)
    for i in range(0, length, n):
        start = i
        end = min(i+n-1, length-1)  # provides the group parameters
        while start < end:
            arr[start], arr[end] = arr[end], arr[start]
            start +=1
            end -=1
    return arr

result = reverse_in_groups(lst, group_length)
print(result)


def alternate_reverse_in_groups(arr, n):
    length = len(arr)
    for i in range(0, length, n):
        arr[i:i+n] = reversed(arr[i:i+n])
    return arr