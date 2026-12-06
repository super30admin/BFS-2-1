class Solution:
    def getImportance(self, employees: List['Employee'], id: int) -> int:
        employee_map = {emp.id: emp for emp in employees}

        def dfs(emp_id):
            emp = employee_map[emp_id]
            total = emp.importance

            for sub_id in emp.subordinates:
                total += dfs(sub_id)

            return total

        return dfs(id)

# Time Complexity: O(n)
# Space Complexity: O(n)