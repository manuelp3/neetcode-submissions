"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        old_to_new = {}
        def dfs(node):
            if not node:
                return
            if node not in old_to_new:
                curr = Node(node.val, node.next, node.random)
                old_to_new[node] = curr
                curr.next = dfs(node.next)
                curr.random = dfs(node.random)
            else:
                return old_to_new[node]
            return curr
        
        first = dfs(head)
        return first