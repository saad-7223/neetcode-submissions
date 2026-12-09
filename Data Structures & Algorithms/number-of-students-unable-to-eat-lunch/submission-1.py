class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        stq = deque(students)
        saq = deque(sandwiches)
        count = len(students)
        
        while stq and count > 0:
            # case 1 : if both same
            if stq[0] == saq[0]:
                stq.popleft()
                saq.popleft()
                count = len(stq)

            # case 2 if both different 
            else:
                ele = stq.popleft()
                stq.append(ele)
                # this counter is for checking continous same character
                count -= 1

        return len(stq)