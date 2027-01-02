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

        if not head:
            return None
        nodes = dict()
        nodes[head] = Node(head.val)
        curr = head

        while curr:

            if curr.next:
                if curr.next not in nodes:
                    nodes[curr.next] = Node(curr.next.val)

                nodes[curr].next = nodes[curr.next]

            if curr.random:

                if curr.random not in nodes:
                    nodes[curr.random] = Node(curr.random.val)

                nodes[curr].random = nodes[curr.random]

            curr = curr.next

        return nodes[head]







        