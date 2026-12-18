# Given a stream of characters, find the first non-repeating character from stream. You need to tell the first non-repeating character in O(1) time
def findFirstNonRepeating():

    # hllDll[ptr] contains pointer to a DLL node if ptr is present in DLL. If ptr is not present, then inDLL[ptr] is NULL
    hllDll = []
 
    stream = "bbcdcca"
 
    for i in range(len(stream)):
      x = stream[i]
 
      # If the character is not in DLL, then add this
      # at the end of DLL
      if not x in hllDll:
        hllDll.append(x)
      else:
        hllDll.remove(x)
 
      if len(hllDll) != 0:
        print ("first non repeating character ",)
        print (str(hllDll[0]))

findFirstNonRepeating()

#********************************************************************************************************************

class DLLNode:
    def __init__(self, value):
       self.value = value
       self.prev = None
       self.next = None

class DLL:
    def __init__(self):
        self.ascii_map = {}
        self.head = DLLNode(None)
        self.tail = DLLNode(None)
        self.head.next = self.tail
        self.tail.prev = self.head

    def deleteNode(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def moveToTail(self, node):
        node.prev = self.tail.prev
        node.prev.next = node
        node.next = self.tail
        self.tail.prev = node

    def printFirstCharectet(self, ch):
        if ch in self.ascii_map:
            if self.ascii_map[ch] == " ":
                print(f"Charectedr {ch} already repeated twice")

            elif self.ascii_map[ch]:
                node = self.ascii_map[ch]
                self.deleteNode(node)
                self.ascii_map[ch] = " "

        else:
            node = DLLNode(ch)
            self.ascii_map[ch] = node
            self.moveToTail(node)

        if self.head.next.value:
            print (f"first non repeating character is: {self.head.next.value}")


if __name__ == "__main__":
    ds = DLL()
    stream = "bbcdcca"
 
    for i in range(len(stream)):
        ds.printFirstCharectet(stream[i])