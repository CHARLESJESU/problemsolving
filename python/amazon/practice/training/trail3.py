arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

def all_subset_sums(arr):
    unique_sums = set()

    def dfs(index, current_sum):
        if index == len(arr):
            unique_sums.add(current_sum)
            return
       
        dfs(index + 1, current_sum + arr[index])
        print(index)
        
    
        dfs(index + 1, current_sum)

    dfs(0, 0)
    return unique_sums

sums = all_subset_sums(arr)
print(sums)
