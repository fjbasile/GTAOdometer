import math
import random 

##Converts to a 32-bit hex
def convertToHex32(num):
     return f"{num:08X}"

##Convert to a 4-bit hex
def convertToHex4(num):
    return f"{num:01X}"

##Converts to a 32-bit hex after proprietary Pontiac
##scaling factor that subtracts 5 and multiplies result by 100
def convertToScaledHex32(num):
    return f"{(num-5)*100:08X}"

##Applies a 32-bit mask to a 32-bit integer (num)
## num is passed as a 32-bit hex string
def maskOperation(num, mask):
    return hex(int(num, 16) & mask)

##Linear Relationship for CS1 and CS2 as expressed by this formula:
#Divide the sum of the nibbles by 5 then multiply by (-5x + (10 + 16*floor(x/3)) 
##Then add Nibble X back into it with mask and modulo 15
def csTwoCalc (total, num):
    total = int(total / 5)
    return (-5*total + (10 + 16*math.floor(total/3)) + (int(num,16) & 0x0000000F)) % 15

##Shift through each data-carrying nibble and count the values
def adder(num):
    result = []
    total = 0
    while (num > 0):
        remainder = num % 2 #divide by 2 and get the remainder
        result.insert(0,remainder) #insert the remainder into result list
        num = int(num/2) #divide num by 2
    bits = "" 
    for bit in result:
        bits += str(bit) #append each bit to result list
        if len(bits) == 4: #if there are 4 bits
            total += int(bits,2) #sum them up
            bits = "" #blank it out
    return total #returns the sum of all the nibbles

##Shuffles the nibbles around and inserts parity to nibbles 4 and 5
def shuffler(csTwo, num):
    scrambleIndex = [4,3,2,1,4,5,6,5] #index positions of scrambler
    numStr = [num[scrambleIndex[i]] for i in range(len(scrambleIndex))] #scramble the hex digits to appropriate places
    numStr = [int(numStr[i],16) for i in range(len(numStr))] #convert them from strings to numbers
    
    nib5 = random.randint(0,15) #select a random number for nibble 5
    numStr[5] = nib5 #5th position in numStr list becomes nibble 5
    nib4 = csTwo - nib5 #Nibble 4 is just checksum two minus nibble 5

    if (nib4 < 0): #if nibble 4 goes below 0 after subtraction
        nib4 += 15 #just add 15 back into it
    
    else:
        nib4 = nib4

    numStr[4] = nib4 #the 4th position in the numStr list will become nibble 4
    numStr = [convertToHex4(i) for i in numStr] #convert the integers to 4-bit hex characters
    return "".join(numStr)
    

mileage = 164435
hexConv = convertToScaledHex32(mileage)
csOne = adder(int(hexConv,16))
csTwo = csTwoCalc(csOne, hexConv)
shuffledValues = shuffler(csTwo, hexConv)


print (shuffledValues)
