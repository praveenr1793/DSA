# Impliment the pow(x,n) function. Should perform x^n


def pow(x, n):
    if n==0:
        return 1
    result = pow(x, n // 2)
    if n % 2 == 0:
        return result * result
    else:
        return x * result * result


print(pow(2, 4))
