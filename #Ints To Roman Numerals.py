#Ints To Roman Numerals
#Colby Keintz
#Programming Checkpoint Project 1

#dealing with the list or dealing with preloop
first_number = 0
second_number = 0
saved_numbers = [first_number, second_number]

#loop the code so its not twice as long and a lot easier
for i in range(len(saved_numbers)):

    #take input of an string
    roman_numeral = str(input("Enter First Roman Numer (No spaces):"))
    roman_numeral = roman_numeral.upper().strip("")

    #making the number objects real so they can cross refence
    hundred = 0
    #making the 10's number objects
    ninety = 0
    eighty = 0
    seventy = 0
    sixty = 0
    fifty = 0
    fourty = 0 
    thirty = 0
    twenty = 0
    ten = 0
    ##making the 1's number objects
    nine = 0
    eight = 0
    seven = 0
    six = 0
    five = 0
    four = 0
    three = 0
    two = 0
    one = 0

    #checking for 90
    if (roman_numeral.count("XC") > 0 ):
        ninety = roman_numeral.count("XC")
        saved_numbers[i] += ninety * 90

    # hundreads w/ an over estiment if XC 
    if (roman_numeral.count("C") > 0 ):
        hundred = roman_numeral.count("C")
        saved_numbers[i] += hundred * 100
        #making sure that you don't copy a repeat C that was in an XC
        if ninety > 0:
            saved_numbers[i] -= 100

    # now for the ones 
    #checking for 9
    if roman_numeral.count("IX") > 0:
        nine = roman_numeral.count("IX")
        saved_numbers[i] += nine * 9   
        """problem with IX,  10 identifys the X even though it is 9 which makes 9 = 19"""
        """this problem has been fixed 
        with reformating so no extra lines of code just more code to if statment"""
        #checking for 8
    elif roman_numeral.count("VIII") > 0:
        eight = roman_numeral.count("VIII")
        saved_numbers[i] += eight * 8
        #checking for 7
    elif roman_numeral.count("VII") > 0:
        seven = roman_numeral.count("VII")
        saved_numbers[i] += seven * 7
        #checking for 6
    elif roman_numeral.count("VI") > 0:
        six = roman_numeral.count("VI")
        saved_numbers[i] += six * 6
        """4 and 5 are fliped so 5 wont identify the V in IV first"""
        #checking for 4
    elif roman_numeral.count("IV") > 0:
        four = roman_numeral.count("IV")
        saved_numbers[i] += four * 4
    #checking for 5
    elif roman_numeral.count("V") > 0:
        five = roman_numeral.count("V")
        saved_numbers[i] += five * 5
        #checking for 3
    elif roman_numeral.count("III") > 0:
        three = roman_numeral.count("III")
        saved_numbers[i] += three * 3
        #checking for 2
    elif roman_numeral.count("II") > 0:
        two = roman_numeral.count("II")
        saved_numbers[i] += two * 2
        #checking for 1
    elif roman_numeral.count("I") > 0:
        one = roman_numeral.count("I")
        saved_numbers[i] += one

    #checking for 80
    if roman_numeral.count("LXXX") > 0:
        eighty = roman_numeral.count("LXXX")
        saved_numbers[i] += eighty * 80
        #checking 70
    elif roman_numeral.count("LXX") > 0:
        seventy = roman_numeral.count("LXX")
        saved_numbers[i] += seventy * 70
        #checking 60
    elif roman_numeral.count("LX") > 0:
        sixty = roman_numeral.count("LX")
        saved_numbers[i] += sixty * 60
        """40 and 50 are fliped so 50 wont identify the L in XL first"""
        # checking for 40 
    elif roman_numeral.count("XL") > 0:
        fourty = roman_numeral.count("XL")
        saved_numbers[i] += fourty * 40
        #checking for 50
    elif roman_numeral.count("L") > 0:
        fifty = roman_numeral.count("L")
        saved_numbers[i] += fifty * 50
        #checking for 30
    elif roman_numeral.count("XXX") > 0:
        thirty = roman_numeral.count("XXX")
        saved_numbers[i] += thirty * 30
        #checking for 20
    elif roman_numeral.count("XX") > 0:
        twenty = roman_numeral.count("XX")
        saved_numbers[i] += twenty * 20
        #checking for 10
        """double check that this does not relook at XC for 90 & doesn't relook for at the IX in 9"""
    elif ((roman_numeral.count("X") > 0) and not(ninety > 0)) and not(nine > 0):
        ten = roman_numeral.count("X")
        saved_numbers[i] += ten * 10

    print(f"Value of {roman_numeral} :  {saved_numbers[i]}")

#take an input of + - // * %
opporator = str(input("Operator: "))
# making final number a object
final_number = 0

#checking for each opporator then doing which ever oporator is found
if opporator == "+":
    final_number = saved_numbers[1] + saved_numbers[0]
    print(f'Digital sum is: {final_number}')
elif opporator == "-":
    final_number = saved_numbers[1] - saved_numbers[0]
    print(f'Digital sum is: {final_number}')
elif opporator == "/":
    final_number = saved_numbers[0] // saved_numbers[1]
    print(f'Digital quotient is: {final_number} and the remainder is: {final_number}')
elif opporator == "*":
    final_number = saved_numbers[1] * saved_numbers[0]
    print(f'Digital product is: {final_number}') 
elif opporator == "%":
    final_number = saved_numbers[0] % saved_numbers[1]
    print(f'Digital quotient is: {final_number} and the remainder is: {final_number}') 


'''turn roman numberal'''
final_roman_numeral = ""
#adding C for every 100
for i in range(final_number // 100):
    i += 1
    final_roman_numeral += "C"
'''10s digits'''
#making sure that inbetween 10 - 30 would output the x's
if 0 < (final_number % 100) // 10 <= 3:
    for v in range((final_number % 100) // 10):
        final_roman_numeral += "X"
#out putting if 40
elif ((final_number % 100) // 10) == 4:
    final_roman_numeral += "XL" 
#outputting if its 90
elif ((final_number %  100) // 10) == 9:
        final_roman_numeral += "XC"
#dealing with 50
elif ((final_number %  100) // 10) >= 5:        
    final_roman_numeral += "L"
    #this is sepcificly adding a I for 60-80 b/c they need a I after a V
    for v in range(((final_number % 100) // 10) - 5):
        final_roman_numeral += "X"
        v += 1
        '''ones place'''
#checking from 1-3
if 0 < (final_number % 10) <= 3:
    for v in range(final_number % 10):
        final_roman_numeral += "I"
#checking if its 4
elif (final_number % 10) == 4:
    final_roman_numeral += "IV" 
#assing IX to 9 
elif (final_number % 10) == 9:
    final_roman_numeral += "IX"
#dealing with 5
elif (final_number % 10) >= 5:
    final_roman_numeral += "V"
    #this is sepcificly adding a I for 6-8 b/c they need a I after a V
    for v in range((final_number % 10) - 5):
        final_roman_numeral += "I"
        v += 1

#final print
if opporator == "+":
    print(f'Roman sum is: {final_roman_numeral}')
elif opporator == "-":
    print(f'Roman sum is: {final_roman_numeral}')
elif opporator == "/":
    print(f'Roman quotient is: {final_roman_numeral} and the remainder is: {final_roman_numeral}')
elif opporator == "*":
    print(f'Roman product is: {final_roman_numeral}') 
elif opporator == "%":
    print(f'Roman quotient is: {final_roman_numeral} and the Roman remainder is: {final_roman_numeral}')