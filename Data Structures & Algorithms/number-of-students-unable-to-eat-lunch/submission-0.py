class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        stq = deque(students)
        saq = deque(sandwiches)
        count = len(students)
        
        while stq and count > 0:
            if stq[0] == saq[0]:
                stq.popleft()
                saq.popleft()
                count = len(stq)

            else:
                ele = stq.popleft()
                stq.append(ele)
                count -= 1

        return len(stq)