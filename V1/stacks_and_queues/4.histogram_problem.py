"""Histogram Problem
Asked In: AmazonIBM-ISL
Given n non-negative integers representing the histogram's bar height where the width of each bar is 1, find the area of largest rectangle in the this histogram Asked in : Amazon, IBM-ISL

Example:

Input: [2,1,5,6,2,3]
Output: 10
Problem level: Hard"""


def mySolution(heights):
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

"""Same solution as above just that stack is initialised differently"""
def mySolution(heights):
        stack = [-1]

        maxarea = 0
        for i in range(len(heights)):

            while stack[-1] != -1 and heights[stack[-1]] >= heights[i]:
                maxarea = max(maxarea, heights[stack.pop()] * (i - stack[-1] - 1))
            stack.append(i)

        while stack[-1] != -1:
            maxarea = max(maxarea, heights[stack.pop()] * (len(heights) - stack[-1] - 1))
        return maxarea

heights = [2, 1, 5, 6, 2, 3]
finalResult = mySolution(heights)
expected = 10
print(finalResult)

heights = [2, 4]
finalResult = mySolution(heights)
expected = 4
print(finalResult)

heights = [6, 2, 5, 4, 5, 1, 6]
finalResult = mySolution(heights)
expected = 12
print(finalResult)
