# Given a 2d matrix, find a path from the top left corner to bottom right corner. Assume there exists at least one path, and you only need to find one valid path. You can move up, right, down, left at any position with extra Space Complexity O(m + n)

def findPaths(mat, i, j):

    result = []
    row = len(mat)
    col = len(mat[0])
    visited = [[False]*col]*row
    print(dfs_traversal_matrix(mat, i, j, result, visited))
    print(result)
    print(visited)
    # write your code here
    return None
 
def dfs_traversal_matrix(mat, i, j, res, visited):
    r = len(mat)
    c = len(mat[0])

    if i==(r-1) and j==(c-1):
        print("am i")
        visited[i][j]=True
        res.append((i,j))
        return True

    found = False
    print("fff",i,j)
    print(visited)

    if 0<=i and i<r and 0<=j and j<c and mat[i][j]==1 and visited[i][j]==False:

        visited[0][0]=True
        print("sss",i,j)
        print(visited)
        res.append((i,j))

        if found==False:
            found = dfs_traversal_matrix(mat, i, j+1, res, visited)


        if found==False:
            found = dfs_traversal_matrix(mat, i+1, j, res, visited)


        if found==False:
            found = dfs_traversal_matrix(mat, i, j-1, res, visited)


        if found==False:
            found = dfs_traversal_matrix(mat, i-1, j, res, visited)
    return found

if __name__ == '__main__':
 
    mat = [
        [1, 0, 0],
        [1, 1, 0],
        [0, 1, 1]
    ]
 
    # start from (0, 0) cell
    x = y = 0
 
    findPaths(mat,x, y)