def permutation(num:list[int])->list[list[int]]:
    return recursive(num,[],[])
def recursive(nums, temp,result):
    if len(nums)==len(temp):
        result.append(temp.copy())
        print(result)
        return None
    
    for i in range(len(nums)):
        if nums[i] not in temp:
            temp.append(nums[i])
            recursive(nums,temp,result)
            temp.pop()
    return result

print(permutation([1,2,3]))
