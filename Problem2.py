#Time Complexity : O(N) Where N is number of employees
#Space Complexity : O(N)
#Did this code successfully run on Leetcode : Yes
#Any problem you faced while coding this : No
class Solution:
    def getImportance(self, employees: List['Employee'], id: int) -> int:
        emp_map = {e.id: e for e in employees}
        
        def dfs(emp_id):
            employee = emp_map[emp_id]
            return employee.importance + sum(dfs(sub_id) for sub_id in employee.subordinates)
        
        return dfs(id)
