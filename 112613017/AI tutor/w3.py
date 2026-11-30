def is_valid(s:str) -> bool:
    s = s.strip()
    if not s or s == '+' or s == '-':
        return False
    if s[0] in {'+', '-'}:
        s = s[1:]
    for ch in s:
        if ch < '0' or ch > '9':
            return False
    return True

def main(nums: list[str]) -> tuple[int, int, float]:
    count = 0
    sum = 0
    for num in nums:
        if is_valid(num):
            count += 1
            sum += int(num)
    return (count, sum, sum / count) if count > 0 else (0, 0, 0.0)

print(str((1,2)))