#Q. Write a function to calculate simple interest and add a docstring explaining parameters.
def simple(p,n,r):
    '''Takes principle,rate,and no of years and caculate si'''
    si=p*n*r/100
    return si


print(simple.__doc__)
