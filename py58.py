#Program to find the number of zero bits and one bits present in a numnber
#Functions taking our number as input 

def numberofBits(n):
    ones = 0
    zeros = 0
    #While our number is greater than 0 check last bit and right shift
    while (n):
        #Use AND operation to check last bit is 1 or 0
        if (n&1==1):
            ones+=1
        else:
            zeros+=1
        #Right shifts the number remove the last bit that we just checked
        n >>=1
        print("\n\nOnes = ",ones,"\nZeros",zeros)
        number = int(input("Enter your number:"))
        numberofBits(number)
        