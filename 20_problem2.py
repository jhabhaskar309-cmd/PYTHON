# The `game()` function in a program lets a user play a game and returns the score as an integer. 
# You need to read a file `Hi-score.txt`, which is either blank or contains the previous Hi-score. 
# You need to write a program to update the Hi-score whenever the `game()` function breaks the Hi-score.

import random      #Imports the random module so that we can generate random numbers.

def game():                                 #Creates a function named game().
    print("you are playing the game..")
    score = random.randint(1, 1000)         #randint() generates a random integer.

    #Fetch the hiscore
    with open("20_hiscore.txt") as f:
        hiscore = f.read()
        if(hiscore!=""):
            hiscore = int(hiscore)        #If the file is not empty, convert the high score from string to integer.
        else:
            hiscore = 0                   #If the file is empty, assign 0 as the high score.

    print(f"your score: {score}")
    if(score>hiscore):                    #Now we compare the current score with the previous high score.

        #write this hiscore to the file
        with open("20_hiscore.txt", "w") as f:
            f.write(str(score))           #str(score) converts the integer into a string.
                                          #f.write() writes the new score into the file.

    return score      #Returns the generated score whenever game() is called.

game()                #Calls the function and starts the game.