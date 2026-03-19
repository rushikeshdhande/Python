def CountSmall(Brr):
    iCount = 0
    
    for i in range(len(Brr)):
        if(Brr[i] >= 'a' and Brr[i]<='z'): # Issue
            iCount = iCount +1
            
    return iCount
    
def  main():
    print("Enter string :")
    Arr = input()
    Ret = CountSmall(Arr)
     
    print("Small letters is ",Ret)
     
main()
