# A number is called as a Jumping Number if all adjacent digits in it differ by 1. The difference between ‘9’ and ‘0’ is not considered as 1. Given a positive number x, print all Jumping Numbers smaller than or equal to x in Time Complexity O(Jumping_Numer) Asked in : Morgan Stanley, OLA, NetApp


# Understanding Queue based approach to Jumping Number problem
# Asked In: Morgan StanleyOLANetApp


class Queue:
    def __init__(self):
        self.lst = []

    def enqueue(self, ele):
        self.lst.append(ele)

    def dequeue(self):
        return self.lst.pop(0)

    def is_empty(self):
        return True if not self.lst else False  # return self.lst == []


def minJumpsToEnd(target):
    # Practise Yourself :  Write your code Here
    result = [0]
    qu = Queue()

    _ = [qu.enqueue(i) for i in range(1, 10)]

    while not qu.is_empty():
        num = qu.dequeue()
        result.append(num)

        last_dig = num % 10

        #If last digit is 0, append next digit only
        if last_dig == 0:
            val = num * 10 + last_dig + 1
            if val <= target:
                qu.enqueue(val)

        #If last digit is 9, append previous digit only
        elif last_dig == 9:
            val = num * 10 + last_dig - 1
            if val <= target:
                qu.enqueue(val)

        #If last digit is neighter 0 nor 9, append both previous and next digits
        else:
            val1 = num * 10 + last_dig + 1
            val2 = num * 10 + last_dig - 1
            if val1 <= target:
                qu.enqueue(val1)
            if val2 <= target:
                qu.enqueue(val2)

    return result


no = 23114
# array1 = []
# while no:
#     array1.insert(0, no % 10)
#     no = no // 10
# print(array1)
# array1 = [2, 3, 1, 1, 4]
# size = len(array1)

num = 10
# Calling the minJumpsToEnd function
print("Minimum number of jumps to reach end is ", minJumpsToEnd(num))
