def merge(left, right):
    result = []
    i = 0
    j = 0
    len_l = len(left)
    len_r = len(right)
    while i < len_l and j < len_r:
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    if i < len_l:
        result.extend(left[i:])
    if j < len_r:
        result.extend(right[j:])
    return result


def merge_sort(L):
    if len(L) <= 1:
        return L[:]
    mid = len(L) // 2
    left = merge_sort(L[:mid])
    right = merge_sort(L[mid:])
    return merge(left, right)


def lower_bound(L, target):
    """回傳第一個 >= target 的索引"""
    low = 0
    high = len(L)
    while low < high:
        mid = (low + high) // 2
        if L[mid] < target:
            low = mid + 1
        else:
            high = mid
    return low


def upper_bound(L, target):
    """回傳第一個 > target 的索引"""
    low = 0
    high = len(L)
    while low < high:
        mid = (low + high) // 2
        if L[mid] <= target:
            low = mid + 1
        else:
            high = mid
    return low


def count_close_pairs(a, b, d):
    if not a or not b:
        return 0

    # 對較短的 list 做排序、較長的 list 做查詢（僅交換區域參考，不修改輸入）
    if len(a) < len(b):
        query_list, target_list = b, a
    else:
        query_list, target_list = a, b

    sorted_target = merge_sort(target_list)

    total = 0
    for x in query_list:
        left = lower_bound(sorted_target, x - d)
        right = upper_bound(sorted_target, x + d)
        total += right - left
    return total
