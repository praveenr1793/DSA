"""Find Maximum size rectangle in Binary Sub-matrix
Asked In: FacebookGoogleUber
Given a binary matrix, find the maximum size rectangle binary-sub-matrix with all 1’s Asked in : Facebook, Google, Uber

Example:

Input:
[
  [1,0,1,0,0],
  [1,0,1,1,1],
  [1,1,1,1,1],
  [1,0,0,1,0]
]
Output: 6
Hint : Similar to Histogram Problem
Problem level: Medium

"""

# def mysolution(array):
#     pass
def mysolution(heights):
    maxarea = 0
    stack = [0]

    for i in range(1, len(heights)):
        while stack and heights[stack[-1]] > heights[i]:
            height = heights[stack.pop()]
            end = i
            start = stack[-1] + 1 if stack else 0
            area = height * (end - start)
            maxarea = max(maxarea, area)
        stack.append(i)

    while stack:
        height = heights[stack.pop()]
        end = len(heights)
        start = stack[-1] + 1 if stack else 0
        area = height * (end - start)
        maxarea = max(maxarea, area)
    return maxarea

def find_max_size_rect(mat):
    r = len(mat)
    c = len(mat[0])
    maxarea = 0
    row = [0]*c

    for i in range(r):
        for j in range(c):

            if mat[i][j] == 1:
                row[j] = row[j] + mat[i][j] # or 1
        maxarea = max(maxarea, mysolution(row))
    
    return maxarea

mat = [
  [1,0,1,0,0],
  [1,0,1,1,1],
  [1,1,1,1,1],
  [1,0,0,1,0]
]

print(find_max_size_rect(mat))