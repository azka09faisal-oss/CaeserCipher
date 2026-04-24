# Welcome to your Python project!

#we do the actual shifting up the alphabet outside the loop, to make sure its more organized
def shiftLetterUp(char, shiftedBy):
    lowerCaseLetters = "abcdefghijklmnopqrstuvwxyz"
    upperCaseLetters = lowerCaseLetters.upper()
    newChar = ""
    if char in lowerCaseLetters:
        newIndex = lowerCaseLetters.index(char)+ shiftedBy #check if it's a valid index in the list
        newIndex %= len(lowerCaseLetters) #if the new index is outside the list, it wraps back to the beginning
        newChar = lowerCaseLetters[newIndex]
    elif char in upperCaseLetters: #do the same for uppercase letters
        newIndex = upperCaseLetters.index(char)+ shiftedBy
        newIndex %= len(upperCaseLetters)
        newChar = upperCaseLetters[newIndex]
    return newChar

def shiftLetterDown(char, shiftedBy):
    lowerCaseLetters = "abcdefghijklmnopqrstuvwxyz"
    upperCaseLetters = lowerCaseLetters.upper()
    newChar = ""
    if char in lowerCaseLetters:
        newIndex = lowerCaseLetters.index(char)- shiftedBy #we subtract this time
        newIndex %= len(lowerCaseLetters)
        newChar = lowerCaseLetters[newIndex] #return this character
    elif char in upperCaseLetters: #do the same for the uppercase letters
        newIndex = upperCaseLetters.index(char)- shiftedBy
        newIndex %= len(upperCaseLetters)
        newChar = upperCaseLetters[newIndex]
    return newChar

#make sure we can repeat the process using a loop
choice=1
while(choice!=0):
    #decide if we want to encrypt or decrypt
    letters = "abcdefghijklmnopqrstuvwxyz"
    choice = int(input("do you want to encrypt or decrypt? \nEnter 1 to encrypt \nEnter 2 to decrypt\nEnter 0 to Exit"))
    #code the encrypting process
    if(choice==1):
        encrypt = input("Enter the message you want to encrypt")
        encryptedMessage = ""
        shift = int(input("Enter how many letters in the alphabet you want to shift by"))
        #shift all the letters one by one
        for character in encrypt:
            if character.lower() in letters:
                encryptedMessage+= shiftLetterUp(character, shift)
            else:
                encryptedMessage+=character
        print(encryptedMessage)
    elif(choice==2):
        decrypt = input("Enter the message you want to decrypt")
        decryptedMessage = ""
        shift = int(input("Enter how many letters in the alphabet you want to shift by"))
#shift all the letters one by one
        for character in decrypt:
            if character.lower() in letters:
                decryptedMessage+= shiftLetterDown(character, shift)
            else:
                decryptedMessage+=character
        print(decryptedMessage)
    elif(choice==0):
        print("Goodbye! Hope you had fun and learned something new")
    else:
        print("Enter, 1,2, or 0")


