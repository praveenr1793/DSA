# Given that integers are being read from a data stream. Find median of all the elements read so far starting from the first integer till the last integer. The data stream can be any source of data, example: a file, an array of integers etc Asked in : Google, Amazon, Flipkart, SapLabs, WalmartLabs


class MedianFinder():

    def __init__(self) -> None:
        self.max_heap = []
        # self.count_left = 0

        self.min_heap = []
        # self.count_right = 0

        self.meadian = None

    def max_heapify_up(self, child_idx):

        parent_idx = (child_idx-1)//2

        if parent_idx>=0 and self.max_heap[parent_idx] < self.max_heap[child_idx]:
            self.max_heap[parent_idx], self.max_heap[child_idx] = self.max_heap[child_idx], self.max_heap[parent_idx]

            self.max_heapify_up(parent_idx)

    def min_heapify_up(self, child_idx):

        parent_idx = (child_idx-1)//2

        if parent_idx>=0 and self.min_heap[parent_idx] > self.min_heap[child_idx]:
            self.min_heap[parent_idx], self.min_heap[child_idx] = self.min_heap[child_idx], self.min_heap[parent_idx]

            self.min_heapify_up(parent_idx)

    def max_heapify_down(self, parent_idx):
        left = 2*parent_idx + 1
        right = 2*parent_idx +2
        child_idx = None

        if left < len(self.max_heap):
            child_idx = left
            if right < len(self.max_heap) and self.max_heap[left] < self.max_heap[right]:
                child_idx = right
            
            if self.max_heap[parent_idx] < self.max_heap[child_idx]:
                self.max_heap[parent_idx], self.max_heap[child_idx] = self.max_heap[child_idx], self.max_heap[parent_idx]
                self.max_heapify_down(child_idx)

    def min_heapify_down(self, parent_idx):
        
        left = 2*parent_idx + 1
        right = 2*parent_idx +2
        child_idx = None

        if left < len(self.min_heap):
            child_idx = left
            if right < len(self.min_heap) and self.min_heap[left] > self.min_heap[right]:
                child_idx = right
            
            if self.min_heap[parent_idx] > self.min_heap[child_idx]:
                self.min_heap[parent_idx], self.min_heap[child_idx] = self.min_heap[child_idx], self.min_heap[parent_idx]
                self.min_heapify_down(child_idx)

    def add_number(self, num):
        # Insert first element into min heap
        if not self.max_heap and not self.min_heap:
            self.min_heap.append(num)
            # self.count_right += 1
            return

        # Insert second element into max/min heap (small no to max & large no to min heap)
        if not self.max_heap:
            if num < self.min_heap[0]:
                self.max_heap.append(num)
            else: 
                self.max_heap[0] = self.min_heap[0]
                self.min_heap.append(num)
            # self.count_left += 1
            return

        # Handle if maxheap has more elements than min heap(by 2)
        # if len(self.max_heap) >= len(self.min_heap)+1:
        #     val = self.max_heap[0]
        #     self.max_heap[0] = self.max_heap.pop()
        #     self.max_heapify_down(0)

        #     self.min_heap.append(val)
        #     self.min_heapify_up(len(self.max_heap)-1)

        # Handle if minheap has more elements than max heap(by 2)
        # if len(self.min_heap) >= len(self.max_heap)+1:
        #     val = self.min_heap[0]
        #     self.min_heap[0] = self.min_heap.pop()
        #     self.min_heapify_down(0)

        #     self.max_heap.append(val)
        #     self.max_heapify_up(len(self.max_heap)-1)


        # add nos smaller than maxheap-root to max-heap & heapify up
        if num < self.max_heap[0]:

            # Handle if maxheap has more elements than min heap(by 2)
            if len(self.max_heap) >= len(self.min_heap)+1:
                val = self.max_heap[0]
                self.max_heap[0] = self.max_heap.pop()
                self.max_heapify_down(0)

                self.min_heap.append(val)
                self.min_heapify_up(len(self.min_heap)-1)

            self.max_heap.append(num)
            self.max_heapify_up(len(self.max_heap)-1)

        # add nos greater than maxheap-root to min-heap & heapify up
        if num > self.max_heap[0]:
            # Handle if minheap has more elements than max heap(by 2)
            if len(self.min_heap) >= len(self.max_heap)+1:
                val = self.min_heap[0]
                self.min_heap[0] = self.min_heap.pop()
                self.min_heapify_down(0)

                self.max_heap.append(val)
                self.max_heapify_up(len(self.max_heap)-1)

            self.min_heap.append(num)
            self.min_heapify_up(len(self.min_heap)-1)


    def find_median(self):
        if len(self.max_heap) == len(self.min_heap):
            self.median = (self.max_heap[0] + self.min_heap[0])/2

        elif len(self.max_heap) > len(self.min_heap):
            self.median = self.max_heap[0]

        else: self.median = self.min_heap[0]

        return self.median
if __name__=="__main__":

    S = MedianFinder()
    S.add_number(12)
    S.add_number(4)
    print(f"{S.max_heap}        {S.min_heap}")
    result = S.find_median()
    print(result)
    S.add_number(5)
    print(f"{S.max_heap}        {S.min_heap}")
    result = S.find_median()
    print(result)
    S.add_number(6)
    S.add_number(8)
    print(f"{S.max_heap}        {S.min_heap}")
    result = S.find_median()
    print(result)
    S.add_number(24)
    print(f"{S.max_heap}        {S.min_heap}")
    result = S.find_median()
    print(result)
    S.add_number(26)
    print(f"{S.max_heap}        {S.min_heap}")
    result = S.find_median()
    print(result)
    S.add_number(0)
    S.add_number(1)
    S.add_number(2)
    S.add_number(3)
    S.add_number(-1)
    print(f"{S.max_heap}        {S.min_heap}")
    result = S.find_median()
    print(result)