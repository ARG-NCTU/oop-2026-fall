from typing import List
class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        counts = [students.count(0), students.count(1)]
        for i, s in enumerate(sandwiches):
            if counts[s] == 0:
                return len(sandwiches) - i
            counts[s] -= 1
        return 0
