# Solved on the day of July 24th 2026
def Get_Sum_Of_Multiples(number:int):
    multiples:tuple(int,int) = (3,5) # Define the multiples
    
    # Define the list of multiples, empty for now
    all_multiples:list[int] = [] 
    
    # Loop through 'number' times
    for i in range(number):
        
        # Loop through the multiples
        for multiple in multiples:
            
            # Check if the remainder is zero
            # Then it is a multiple
            if i % multiple == 0:
                all_multiples.append(i) # Add to the list
    
    # Return the sum of the multiples
    # built in function
    return sum(all_multiples)

print(Get_Sum_Of_Multiples(10)) # Outputs 23
print(Get_Sum_Of_Multiples(1000)) # Outputs 266333
