


def main():
# Welcomes the user and shows trivia categories.
    print("Welcome to the Trivia Game!")
    categories =["Geography","Food","History"]


    while len(categories)> 0:  # While the list has elements, the while loop will repeat.
        print("Choose a category or exit to finish the game:")
        
        for cat in categories:
            print("-", cat)
            
        user_input = input("I choose:")
        
        if user_input == "exit":
            break #If the user enters exit, the while loop ends.

        if user_input in categories:
            score=0 # score starts in zero.
            
            """The questions are displayed based on the user's choice.
            Each category has 04 questions with only one correct answer.
            If the answer is correct, the user receives +1."""
            
            #Geography category block
            if user_input == "Geography" or user_input == "geography":
                #Question 1  
                question = input("What is the capital of Peru?")
                #Correct answer
                if question == "Lima":
                    print("That is correct!")
                    score+=1
                # Wrong answer
                else: 
                    print("Nice try, but the correct answer is Lima.")
            
                #Question 2  
                question = input("Which country has the shape of a boot?")
                #Correct answer 
                if question == "Italy":
                    print("That is correct!")
                    score+=1
                #Wrong answer
                else: 
                    print("Nice try, but the correct answer is Italy.")
   
                #Question 3 
                question = input("Which is the longest river in the world?")
                #Correct answer
                if question == "Amazon":
                    print("That is correct!")
                    score+=1
                #Wrong answer    
                else: 
                    print("Nice try, but the correct answer is Amazon.")
            
                #Question 4    
                question = input("In which continent is the Sahara desert?")
                #Correct answer    
                if question == "Aphrica":
                    print("That is correct!")
                    score+=1
                #Wrong answer   
                else: 
                        print("Nice try, but the correct answer is Aphrica.")
 #Food category block
            elif user_input == "Food" or user_input == "food":
                #Question 1
                question = input("What is the main ingredient of guacamole?")
                #Correct answer 
                if question == "Avocado" or question == "avocado":
                    print("That is correct!")
                    score+=1
                #Wrong answer
                else: 
                    print("Nice try, but the correct answer is avocado.")
                #Question 2  
                question = input("Which country is famous for sushi?")
                #Correct answer 
                if question == "Japan":
                    print("That is correct!")
                    score+=1
                #Wrong answer
                else: 
                    print("Nice try, but the correct answer is Japan.")
                #Question 3
                question = input("Which type of rice is commonly used to make risotto?")
                #Correct answer 
                if question == "Arborio" or question == "arborio":
                    print("That is correct!")
                    score+=1
                #Wrong answer
                else: 
                    print("Nice try, but the correct answer is Arborio.")
                #Question 4    
                question = input("What is the name of the famous Peruvian raw fish dish?")
                #Correct answer
                if question == "Ceviche" or question =="Cebiche":
                    print("That is correct!")
                    score+=1
                #Wrong answer
                else: 
                    print("Nice try, but the correct answer is Ceviche or Cebiche.")
    
 #History category block

            elif user_input == "History" or  user_input == "history":
            #Question 1  
                question = input("Who was the first person to step on the moon?")
            #Correct answer
                if question == "Neil Armstrong" or == "Armstrong":
                    print("That is correct!")
                    score+=1
            # Wrong answer
                else: 
                    print("Nice try, but the correct answer is Neil Armstrong.")
    
            #Question 2 
                question = input("What was the name of the ship that sank in 1912?")
            #Correct answer
                if question == "Titanic":
                    print("That is correct!")
                    score+=1
            # Wrong answer
                else: 
                    print("Nice try, but the correct answer is Titanic.")

            #Question 3 
                question = input("In which country were the first Olympic Games held in ancient times?")
            #Correct answer
                if question == "Greece":
                    print("That is correct!")
                    score+=1
            # Wrong answer
                else: 
                    print("Nice try, but the correct answer is Greece.")

            #Question 4 
                question = input("What is the name of the famous wall in China?")
            #Correct answer
                if question == "The Great Wall":
                    print("That is correct!")
                    score+=1
            # Wrong answer
                else: 
                    print("Nice try, but the correct answer is The Great Wall.")
            #Remove the category that was played
            categories.remove (user_input)  
            print(f"Category finished. Your score is: {score}/4") 
        else:
            print("Category already played. Please select another one or exit.")

    print(f"Thank you for playing!")

if __name__ == "__main__":
    main()
