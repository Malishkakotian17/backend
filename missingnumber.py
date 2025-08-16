def find_missing(num):
    n= len(num)+1
    return n*(n+1)//2-sum(num)

print (find_missing([1,2,3,5,6]))