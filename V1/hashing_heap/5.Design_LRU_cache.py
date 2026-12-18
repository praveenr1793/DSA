# Design and implement a data structure for Least Recently Used (LRU) cache. It should support the following operations: get(key)and set(key,value)

# Class for a Doubly LinkedList Node
class DLLNode:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev = None
        self.Next = None

# LRU cache class
class LRUCache:

    def __init__(self, capacity):
        # capacity:  capacity of cache
        # Initialize all variable

        self.map = {}
        self.capacity = capacity
        self.count = 0

        self.head = DLLNode(0, 0)
        self.tail = DLLNode(0, 0)

        self.head.next = self.tail
        self.tail.prev = self.head

    def deleteNode(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def moveToHead(self, node):
        node.next = self.head.next
        node.next.prev = node
        node.prev = self.head
        self.head.next = node

   # This method works in O(1)
    def get(self, key):
        if key in self.map:
            node = self.map[key]
            result = node.value
            self.deleteNode(node)
            self.moveToHead(node)
            print(f'Got the value : {result} for the key: {key}')
            return result
        print(f'Did not get any value for the key: {key}')
        return -1

    # This method works in O(1)
    def put(self, key, value):
        print(f'going to set the (key, value) : ( {key}, {value})')
        if key in self.map:
            node =  self.map[key]
            node.value = value
            self. deleteNode(node)
            self.moveToHead(node)

        else:
            node = DLLNode(key, value)
            self.map[key] = node
            if self.count < self.capacity:
                self.count += 1
                self.moveToHead(node)
            else:
                del self.map[self.tail.prev.key]
                self.deleteNode(self.tail.prev)
                self.moveToHead(node)

if __name__ == "__main__":

    cache = LRUCache(3)

    # it will store a key (1) with value
    # 10 in the cache.
    cache.put(1, 10)
  
    # it will store a key (1) with value 10 in the cache.
    cache.put(2, 20)
    print(f'Value for the key: 1 is {cache.get(1)}')  # returns 10
  
    # evicts key 2 and store a key (3) with
    # value 30 in the cache.
    cache.put(3, 30)
    print(f'Value for the key: 2 is {cache.get(2)}')  # returns -1 (not found)
  
    # evicts key 1 and store a key (4) with
    # value 40 in the cache.
    cache.put(4, 40)
    print(f'Value for the key: 1 is {cache.get(1)}')  # returns -1 (not found)
    print(f'Value for the key: 3 is {cache.get(3)}')  # returns 30
    print(f'Value for the key: 4 is {cache.get(4)}')  # returns 40