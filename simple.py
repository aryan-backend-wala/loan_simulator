# Imagine I give you this array:

# [4, 7, 2, 9, 1]

# Questions like:

# What's the largest number?
# What's the smallest?
# How many even numbers are there?
# Reverse the array.
# Is it sorted?
# Find the index of 9

arr = [4, 7, 2, 9, 1]

for x in range(len(arr) - 1, 0, -1):
    print(x)


def find_index(arr, tar):
    for i, v in enumerate(arr):
        if v == tar:
            return i


find_index(arr, 9)


def sort_arr(arr):
    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            if arr[i] > arr[j]:
                arr[i], arr[j] = arr[j], arr[i]
    return arr


sort_arr(arr)


def reverse_arr(arr):
    new_arr = []
    for x in arr:
        new_arr.insert(0, x)
    return new_arr


reverse_arr(arr)


def largest_number(arr):
    max = 0
    for x in arr:
        if x > max:
            max = x
    return max


def smallest_number(arr):
    min = float("inf")
    for x in arr:
        if x < min:
            min = x
    return min


def even_number_finder(num):
    return num % 2 == 0


def even_number_in_arr(arr):
    count = 0
    for x in arr:
        if even_number_finder(x):
            count += 1
    return count


nums = [2, 7, 11, 15]
target = 9


def twoSum(nums, target):
    seen = {}

    for i, num in enumerate(nums):
        complement = target - num

        if complement in seen:
            return [seen[complement], i]

        seen[num] = i


nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]


def mapDuplicates(arr):
    obj = {}
    for x in arr:
        if x in obj:
            obj[x] = c


obj = {}
x = 4
obj[x] = x * 4
print(obj)
