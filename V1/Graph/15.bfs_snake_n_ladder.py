# Snake and ladder board is given as matrix, find the minimum number of dice throws required to reach the last cell from source cell in Space Complexity O(n) Asked in : Amazon, Flipkart

"""[Every cell is added and removed only once from queue so Space complexity O(n)]
[enqueue or dequeue operation takes O(1) time ] 
Rules The game is played with a cubic die of  faces number 1 to 6

1.Starting from square , land on square  with the exact roll of the die. If moving the number rolled would place the player beyond square , no move is made.
2.If a player lands at the base of a ladder, the player must climb the ladder. Ladders go up only.
3.If a player lands at the mouth of a snake, the player must go down the snake and come out through the tail. Snakes go down only.
Input: [
[-1,-1,-1,-1,-1,-1],
[-1,-1,-1,-1,-1,-1],
[-1,-1,-1,-1,-1,-1],
[-1,35,-1,-1,13,-1],
[-1,-1,-1,-1,-1,-1],
[-1,15,-1,-1,-1,-1]]

Output: 4
Explanation: 
At the beginning, you start at square 1 [at row 5, column 0].
You decide to move to square 2, and must take the ladder to square 15.You then decide to move to square 17 (row 3, column 5), and must take the snake to square 13. You then decide to move to square 14, and must take the ladder to square 35.You then decide to move to square 36, ending the game. It can be shown that you need at least 4 moves to reach the N*N-th square, so the answer is 4.
Hint: Another BFS Application 
"""


class QueueEntry:
    def __init__(self, v=0, dist=0) -> None:
        self.v = v #Vertex/cell number 
        self.dist = dist #Distance of this vertex from source


#This function returns minimum number of dice throws required to reach last cell from 0'th cell in a snake and ladder game. move[] is an array of size N where N is no. of cells on board If there is no snake or ladder from cell i, then move[i] is -1. Otherwise move[i] contains cell to which snake or ladder at i takes to. 

def minDiceThrown(move, N):
  # The graph has N vertices. Mark all the vertices as not visited  
    visited = [False] * N 
    #Create a queue for BFS 
    queue = [] 
    # Mark the node 0 as visited and enqueue it
    visited[0] = True
    # Distance of 0't vertex is also 0 Enqueue 0'th vertex 
    queue.append(QueueEntry(0, 0)) 
    #Do a BFS starting from vertex at index 0 
    curr = QueueEntry() #A queue entry (qe) 

    while queue:
        curr = queue.pop(0)

        if curr.v == N-1:
            break

        next = curr.v+1

        while next <= curr.v+6 and next < N:
            if not visited[next]:

                visited[next] = True

                qe = QueueEntry()
                qe.dist = curr.dist + 1

                qe.v = move[next] if move[next] != -1 else next
                queue.append(qe)
            next += 1
    
    return curr.dist





N = 30
moves = [-1] * N

# Ladders
moves[2] = 21
moves[4] = 7
moves[10] = 25
moves[19] = 28

# Snakes
moves[26] = 0
moves[20] = 8
moves[16] = 3
moves[18] = 6

print("Min Dice throws required is {0}".format(minDiceThrown(moves, N)))