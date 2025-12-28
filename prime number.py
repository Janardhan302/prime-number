def isPrime(n):
    if n<=1:
        return "not prime number"
    for i in range(2,n):
        if n%i==0:
            return "not prime number"
    return "prime number" 
n=int(input("Enter a number:"))
print(isPrime(n))