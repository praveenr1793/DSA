# Given n pairs of parentheses, write a function to generate all combinations of well-formed parentheses.
# Asked In: YahooSamsungExpedia

def printParenthesis(str, n): 
    if(n > 0): 
        validParenthesis(str, 0, n, 0, 0); 
    return; 
  
def validParenthesis(str, ind, n, open, close): 
    #write your code here
    if close == n:
        result.append(''.join(str))
        # print(str)
        return

    if open>close: # when open BRACES ARE GREATER THAN CLOSE BRACES
        str.append('}')
        validParenthesis(str, ind+1, n, open, close+1)
        str.pop()

    if open<n:#when open braces are lesser than N
        str.append('{')
        validParenthesis(str, ind+1, n, open+1, close)
        str.pop()

if __name__ == '__main__':

    N = 2
    result = []
    printParenthesis([], N)
    print(result)