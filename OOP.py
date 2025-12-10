import random
class FruitQuiz:
    # Create a constructor
    def init (self):
        # Create a dictionary of fruits as keys and color as value
        self.fruits = {"mango":"yellow",
                        "orange" : "orange",
                        "strawberry" : "red",
                        "watermelon" : "green-black"}
        
    def quiz(self):
        while(True):

            fruit, color = random.choice(list(self.fruits.items()))

            print("what is the colur of {}".format(fruit))
            user_answer = input()
            if(user_answer.LOWER() == color):
                print("Correct answer")
            else:
                print("Wrong answer")

            option = int(input("enter 0, if you want to play again or enter 1:"))
            break

print("Welcome to fruit quiz")
fq = FruitQuiz()
fq.quiz()           