def subset(nums):
    result = []
    def backtrack(i,curr):
        if i == len(nums):
            result.append(curr[:]) 
            return
        curr.append(nums[i])
        backtrack(i+1 , curr)
        curr.pop()
        backtrack(i+1 , curr)
    backtrack(0,[])

    return result

print(subset([1,2,3]))
        
