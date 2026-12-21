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
        mp={}

        for i in employees:
            mp[i.id]=i

        q=[id]
        res=0
        while q:
            currid=q.pop(0)
            currobj=mp[currid]
            res+=currobj.importance
            for subid in currobj.subordinates:
                q.append(subid)
        return res

        