class Node:

    def __init__(self, key,val):
        self.val = val
        self.key = key
        self.nex = None
        self.prev = None

class LRUCache:

    def __init__(self, capacity: int):

        self.size = capacity
        self.cache = dict()
        self.head = Node(0,0)
        self.tail = Node(0,0)

        self.head.nex = self.tail
        self.tail.prev = self.head

    def get(self, key: int) -> int:

        if key not in self.cache.keys():
            return -1

        curr = self.cache[key]

        # take current out of the linked list
        curr.prev.nex = curr.nex
        curr.nex.prev = curr.prev

        # add current to the front
        curr.nex = self.head.nex
        self.head.nex.prev = curr

        curr.prev = self.head
        self.head.nex = curr

        return curr.val

    def put(self, key: int, value: int) -> None:

        if key in self.cache.keys():
            self.cache[key].val = value
            curr = self.cache[key]

            # take current out of the linked list
            curr.prev.nex = curr.nex
            curr.nex.prev = curr.prev

        else:
            curr = Node(key,value)
            self.cache[key] = curr

        # add current to the front
        curr.nex = self.head.nex
        self.head.nex.prev = curr

        curr.prev = self.head
        self.head.nex = curr

        # if out of capacity
        if len(self.cache) > self.size:

            # take out the last element

            least = self.tail.prev

            least.prev.nex = self.tail
            self.tail.prev = least.prev

            self.cache.pop(least.key)
        
        return
        
        
