def twoSum(nums,target):
    hash = {}
    for i in range(len(nums)):
        complement = target - nums[i]
        if compliment in hash:
            return [hash[compliment], i]
        else:
            hash[nums[i]] = i
