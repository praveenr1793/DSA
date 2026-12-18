# Given k sorted array, write an efficient algorithm to merge them into one sorted array Asked in : GoogleAmazonFlipkart
import sys
class MinHeapNode:
    def __init__(self, i, j, value):
        self.i = i
        self.j = j
        self.value = value

class MinHeap:
    def __init__(self, ar:list, size:int):
        self.heap_size = size
        self.min_heap = ar

    def min_heapify_up(self, child_idx):
        parent_idx = (child_idx-1)//2

        if parent_idx>=0 and self.min_heap[parent_idx].value >self.min_heap[child_idx].value:
            self.min_heap[parent_idx], self.min_heap[child_idx] = self.min_heap[child_idx], self.min_heap[parent_idx]
            self.min_heapify_up(parent_idx)

    def min_heapify_down(self, parent_idx):
        left = 2*parent_idx+1
        right = 2*parent_idx+2

        if left < len(self.min_heap):
            child_idx = left

            if right < len(self.min_heap) and self.min_heap[left].value > self.min_heap[right].value:
                child_idx = right
            
            if self.min_heap[parent_idx].value > self.min_heap[child_idx].value:
                self.min_heap[parent_idx], self.min_heap[child_idx] = self.min_heap[child_idx], self.min_heap[parent_idx]
                self.min_heapify_down(child_idx)

    def get_min(self):
        return self.min_heap[0]
    
    def remove_min(self):
        self.min_heap[0] = self.min_heap.pop()
        self.min_heapify_down(0)


def merge_k_sorted_arrays(mat, k):

    mh = MinHeap([], k)
    node = MinHeapNode(0, 0, mat[0][0])
    mh.min_heap.append(node) # store first elemnt from 1st col of matrix


    result_size = len(mat[0])
    # store rremaining elements of first column and heapify to keep min element at root
    for i in range (1, k):
        node = MinHeapNode(i, 0, mat[i][0])
        mh.min_heap.append(node)
        mh.min_heapify_up(i)
        result_size += len(mat[i])

    result = [0]*result_size

#follow as per algorith and update
    for i in range(result_size):
        root = mh.get_min()
        result[i] = root.value
        print(result)

        mh.remove_min()

        if root.j+1 < len(mat[root.i]): 

            node = MinHeapNode(root.i, root.j+1, mat[root.i][root.j+1])

        else:
            node = MinHeapNode(root.i, root.j, sys.maxsize)
        mh.min_heap.append(node)
    
        mh.min_heapify_up(len(mh.min_heap)-1)
    
    return [x for x in result]

if __name__=="__main__":
    matrix = [ 
        [1, 3, 5, 7], 
        [2, 4, 6, 8], 
        [0, 9, 10, 11] 
         ] 

    print(merge_k_sorted_arrays(matrix, len(matrix)))