# Time Complexity : O(n)
# Space Complexity : O(n)
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No
#Approach: 1. Create a hasmap of id and emp object.
#          2. Define a dfs function that updates the running total for each id and returns the summed total to the caller.
#          3. By the end, the parent caller i.e., given ID, will receive the total imporance for each of its child nodes.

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
        eMap = {emp.id: emp for emp in employees}

        def _findImp(id):
            emp = eMap[id]
            total = emp.importance
            for sub in emp.subordinates:
                total += _findImp(sub)
            return total
        
        return _findImp(id)
