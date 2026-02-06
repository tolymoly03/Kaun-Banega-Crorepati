
print("🎊💸   Welcome to KBC   💸🎊")
question = [
    "How many days in a week?",
    "How many colours in a rainbow?",
    "What has a neck but no head?",
    "Whhich one is not a sanrio character?"
     ]
options = [
    ["A. thirty","B. thirtyone","C. seven","D. eight"],
    ["A. fourteen","B. twelve","C. seven","D. nine"] ,  
    ["A. person","B. bottle","C. giraffe","D. worm"] ,    
    ["A. kuromi","B.sofia ","C. my melody ","D. hello kitty"]
]

answers = ["C","C","B","B"]
levels = [10000,20000,30000,50000]

newq= "best food?\nA.Pizza\nB.Momos\nC.Pasta\nD.Burger"
newq_ans = "C"

used_5050 = False
used_switch = False

for i in range(len(question)):
    print("\nQuestion:", question[i])
    for opt in options[i]:
        print(opt)

    correct_ans = answers[i]

    use = not (used_5050 and used_switch)
    while True:
        user = input("Use lifeline? (Yes/No): ").lower()
        if user not in ["yes", "no"]:
            print("Please enter a valid response: Yes or No")
        elif user == "yes" and not use:
            print("Sorry! All lifelines used.")
            user = "no"
            break
        else: 
            break

    if user.lower() == "yes":
        print(" a.Do you want to use 50/50 LIFELINE \n b.Do you want to use Switch the Question?")
        while True :
            lifeline = input("a or b:")
            if lifeline not in ['a','A','b','B'] :
                print ("Enter an appropriate response !!")
            if lifeline == 'a' and used_5050:
                print("LIFELINE USED: You already used 50/50! Choose 'b' or proceed without.")
            elif lifeline == 'b' and used_switch:
                print("LIFELINE USED: You already used Switch! Choose 'a' or proceed without.")

            else :
                break


        if lifeline.lower() == "a":
            used_5050 = True
            if correct_ans == "C":
                print("The answer is NOT A or D")
            else:
                print("The answer is NOT A or C")    
        elif lifeline == "b":
            used_switch = True
            print(newq)
            correct_ans = newq_ans
        user = input("Your answer:")
    else:
        while True :
            user = input("your answer: ")
            if user not in ['a','A','b','B','c',"C",'d',"D"] :
                print ("Enter an appropriate response !!")
            else : break

    if user.lower() == correct_ans.lower():
        print("Correct! You won", levels[i])
    else:
        print("❌ Wrong answer! Game over.")
        break
        