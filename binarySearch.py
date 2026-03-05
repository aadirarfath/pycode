def f(a,numTofind):
    n=len(a)
    l=0
    r=n-1

    while l<=r:
        m=l+(r-l)//2

        if a[m]==numTofind:
            return m
        elif numTofind<a[m]:
            r=m-1
        else:
            l=m+1    

    return -1
a=[1,3,5,7,9]
x=int(input("Enter  A number to find"))
result=f(a,x)

if result !=-1:
    print(f"The Element {x} is found at index {result}")
else:    
    print(f"The Element {x} is not found at index {result}")