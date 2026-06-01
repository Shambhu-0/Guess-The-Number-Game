import random 

class Game:
    def __init__(self):
        self.levels = { 1:(10,3),
                        2:(50,5),
                        3:(100,7),
                        4:(500,10)
        }
        
        self.level = 1
        self.max_num = 10
        self.lives = 3
        self.my_num  = 0
        self.gameState = True
        self.score = 0
        self.ask_for_retry = False
        
    @staticmethod
    def greeting():
        print("🧩 WElcome to number Guessing Game🧩".center(150))

        
    def choose_lvl(self):
        
        # print("🧩 WElcome to number Guessing Game🧩".center(150))
        
        print("🎲 Please select the level you want to play in...".center(120))
        print("1️⃣ level 1: (1 to 10)(Easy)".center(115))
        print("2️⃣ level 2: (1 to 50)(Medium)".center(117))
        print("3️⃣ level 3: (1 to 100)(Hard)".center(117))
        print("4️⃣ level 4: (1 to 500)(Extreme)".center(120))
        print("\n")
        
        while True:
            try:
                level = int(input("Enter the level number: ".rjust(66)))

                if level in self.levels:
                    
                    self.level = level
                    self.max_num,self.lives = self.levels[level]
                    
                    self.my_num = random.randint(1,self.max_num)
                    
                    break
                
                else:
                    print("Invalid level number".center(150))
            
            except ValueError:
                print("Please enter a number.".center(150))
        
    def print_lives(self):
        print(f"You have {self.lives} live(s)".rjust(100))
        if self.lives < 6:
            print((" 🩵 "* self.lives).center(185))
        else:
            print((" 🩵 "*5).rjust(100))
            print((" 🩵 "*(self.lives - 5)).center(185))
            
    def hint(self,chosen_num):
        
        diff = chosen_num - self.my_num
        
        direction = "higher" if diff < 0 else "lower"

        dist = abs(diff)
        
        if(self.level == 1):
            if(dist > 5):
                print(f"Hint 👂 : You are far go {direction}".center(100))
            elif(dist <= 5 and dist > 2):
                print(f"Hint 👂 : You are not too far go {direction}".center(100))
            else:
                print(f"Hint 👂 : You are almost there just go a little {direction}".center(100))
        elif(self.level == 2):
            if(dist > 25):
                print(f"Hint 👂 : You are very far go {direction}".center(100))
            elif(dist <= 25 and dist > 10):
                print(f"Hint 👂 : You are getting closer but not close enough go {direction}".center(100))
            elif(dist <= 10 and dist >2):
                print(f"Hint 👂 : You are very close go {direction}".center(100))
            else:
                print(f"Hint 👂 : You are almost there just go a little {direction}".center(100))
        elif(self.level == 3):
            if(dist > 50):
                print(f"Hint 👂 : You are very far go {direction}".center(100))
            elif(dist <= 50 and dist > 25):
                print(f"Hint 👂 : You are getting closer but not close enough go {direction}".center(100))
            elif(dist <= 25 and dist >10):
                print(f"Hint 👂 : You are close go {direction}".center(100))
            elif(dist <= 10 and dist > 2):
                print(f"Hint 👂 : You are very close go a little {direction}".center(100))
            else:
                print(f"Hint 👂 : You are almost there just go a little {direction}".center(100))
        elif(self.level == 4):
            if(dist > 250):
                print(f"Hint 👂 : You are very far go {direction}".center(100))
            elif(dist <= 250 and dist > 125):
                print(f"Hint 👂 : You are getting closer but not close enough go {direction}".center(100))
            elif(dist <= 125 and dist > 50):
                print(f"Hint 👂 : You are close go {direction}".center(100))
            elif(dist <= 50 and dist > 10):
                print(f"Hint 👂 : You are very close go a little {direction}".center(100))
            elif(dist <= 10 and dist > 2):
                print(f"Hint 👂 : You are very very close go {direction}".center(100))
            else:
                print(f"Hint 👂 : You are almost there just go a little {direction}".center(100))  
                
    def check(self,chosen_num):
        if(chosen_num == self.my_num):
            print("🎉 BINGOO , You chose the right one 🎉".center(140))
            print("\n")
            self.update_score()
            self.display_score()
            self.ask_for_retry = True
            
            
        else:
            self.lives -= 1
            
            if self.lives == 0:
                print("👎 Game over 👎".center(140))
                print("You are out of lives".center(140))
                print(f"correct answer was {self.my_num}".center(140))
                print("Better luck next time".center(142))
                print("\n")
                
                self.display_score()
                self.ask_for_retry = True
                
                
            else:
                print("😥 OOPS , This wasn't the one 😥".center(140))
                print("\n")    
                self.hint(chosen_num)
                self.ask_for_retry = False
                
    def st_game(self):
        self.choose_lvl()
        
        while self.gameState:
            
            self.print_lives()
            
            try:
                chosen_num = int(input("🎲 Enter your choice: ".rjust(60)))    
                self.check(chosen_num)
            except ValueError:
                print("Please enter a valid number ...".center(120))
                
            if self.ask_for_retry :
                retry = input("Wanna play again[Y/N]: ".rjust(80))
                print("\n")
            
                if retry == "Y" or retry == "y":
                    self.reset()
                else:
                    print(f"Congrats your total score is {self.score}".center(110))
                    self.gameState = False 
            else:
                continue 
    
    def reset(self):
        self.gameState = True
        self.choose_lvl()
        self.ask_for_retry = False
        
    def update_score(self):
        if self.level == 1:
            if self.lives >= 2:
                self.score += 10
            else:
                self.score += 5
        elif(self.level == 2):
            if self.lives >= 3:
                self.score += 10
            else:
                self.score += 5
        elif(self.level == 3):
            if self.lives >= 6:
                self.score += 20
            elif 6 > self.lives >= 3:
                self.score += 10
            else:
                self.score += 5
        else:
            if self.lives >= 8:
                self.score += 50
            elif 8 > self.lives >= 5:
                self.score += 20
            elif 5 > self.lives >= 2:
                self.score += 10
            else:
                self.score += 5

    def display_score(self):
        print(f"Your current score is {self.score}".center(150))
        
game = Game()
game.greeting()
game.st_game()   