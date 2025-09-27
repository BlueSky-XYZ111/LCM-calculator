def lcm(a,b):   
    original_num1 = a 
    original_num2 = b
    
    while(b!=0):
        a , b = b , a % b
    hcf = a 

    lcm = original_num1 * original_num2 / hcf 
    return lcm 

p = int(input("Enter the 1st number: "))
q = int(input("Enter the 2nd number: "))
print(lcm(p,q))