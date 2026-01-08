#24331A05D4
#Prime or not without recursion
n=int(input("Enter a number greater than 0:"))
def prime(n):
    if(n==1):
        print("1 is neither prime nor composite")
    else:
        count=0
        for i in range(1,n+1):
            if(n%i==0):
                count+=1
        if(count==2):
            print(n,"is a prime number.")
        else:
            print(n,"is not a prime number.")
prime(n)