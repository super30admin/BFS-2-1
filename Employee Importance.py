#Problem 2

# First, map every employee ID to their object for easy access.
# Then, do BFS starting from the given employee, adding their importance.
# Keep exploring subordinates until all levels are visited and summed up.

#T: O(n)
#S: O(n), where n is number of employees.

"""
# Definition for Employee.
class Employee:
    def __init__(self, id: int, importance: int, subordinates: List[int]):
        self.id = id
        self.importance = importance
        self.subordinates = subordinates
"""

class Solution:
    def getImportance(self, employees: List['Employee'], id: int) -> int:
        emap = {}
        for emp in employees:
            emap[emp.id] = emp

        q = [id]
        result = 0

        while q:
            emp_id = q.pop(0)
            emp_Obj = emap[emp_id]
            result += emp_Obj.importance

            for sub in emp_Obj.subordinates:
                q.append(sub)

        return result