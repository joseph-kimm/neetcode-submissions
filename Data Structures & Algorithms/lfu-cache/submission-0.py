class Node:

    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.freq = 1
        self.nex = None
        self.prev = None

class DoublyLinkedList:

    def __init__(self):
        self.head = Node(0, 0)
        self.tail = Node(0, 0)

        self.head.nex = self.tail
        self.tail.prev = self.head

        self.size = 0

    def remove(self, node):

        node.prev.nex = node.nex
        node.nex.prev = node.prev

        self.size -= 1

        return

    def add(self, node):

        self.head.nex.prev = node
        node.nex = self.head.nex

        self.head.nex = node
        node.prev = self.head

        self.size += 1

        return

class LFUCache:

    def __init__(self, capacity: int):

        self.size = capacity
        self.cache = dict()
        self.freq = dict()
        self.min_freq = 0

    def get(self, key: int) -> int:

        if not key in self.cache.keys():

            return -1

        curr = self.cache[key]

        self.freq[curr.freq].remove(curr)
        
        if self.freq[curr.freq].size == 0 and self.min_freq == curr.freq:
            self.min_freq += 1

        curr.freq += 1

        if not curr.freq in self.freq.keys():
            self.freq[curr.freq] = DoublyLinkedList()

        self.freq[curr.freq].add(curr)

        return curr.val

    def put(self, key: int, value: int) -> None:

        if key in self.cache.keys():
            curr = self.cache[key]
            curr.val = value

            self.freq[curr.freq].remove(curr)

            if self.freq[curr.freq].size == 0 and self.min_freq == curr.freq:
                self.min_freq += 1

            curr.freq += 1

        else:

            if len(self.cache) == self.size:

                lfu = self.freq[self.min_freq].tail.prev
                self.freq[self.min_freq].remove(lfu)

                self.cache.pop(lfu.key)

            curr = Node(key,value)
            self.cache[key] = curr

            self.min_freq = 1
        
        if not curr.freq in self.freq.keys():
            self.freq[curr.freq] = DoublyLinkedList()

        self.freq[curr.freq].add(curr)

        return







    


        


# Your LFUCache object will be instantiated and called as such:
# obj = LFUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)