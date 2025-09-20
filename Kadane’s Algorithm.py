#Implementation of kadane Algorithm in Python
def kadane_algorithm(arr):
    max_sum = arr[0]
    current_sum = arr[0]
    for num in arr[1:]:
        current_sum = max(num, current_sum + num)
        max_sum = max(max_sum, current_sum)
    return max_sum
#Example usage
print(kadane_algorithm([2, 1, -5, 4, 3, -2]))
print(kadane_algorithm([-2, -3, -1]))