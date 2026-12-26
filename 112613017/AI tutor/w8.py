def countOOOpairs(nums, l=0, r=-1, total=0) -> int:
    if r == -1:
        r = len(nums) - 1
    print(l, r)

    if l > r:
        return 0

    if l == r:
        return total

    mid = (l + r) // 2
    new_total = countOOOpairs(nums, l, mid) + countOOOpairs(nums, mid+1, r)
    new_array = []
    l_index = l
    r_index = mid+1
    while l_index <= mid and r_index <= r:
        if nums[l_index] <= nums[r_index]:
            new_array.append(nums[l_index])
            l_index += 1
        else:
            new_array.append(nums[r_index])
            r_index += 1
            new_total += mid - l_index + 1

    while l_index <= mid:
        new_array.append(nums[l_index])
        l_index += 1

    while r_index <= r:
        new_array.append(nums[r_index])
        r_index += 1

    for i in range(len(new_array)):
        nums[l+i] = new_array[i]
    
    return new_total


print(countOOOpairs([3,3,1]))