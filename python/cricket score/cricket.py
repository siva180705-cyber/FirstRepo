runs = 0
wickets = 0
overs = 0
balls = 0
MAX_OVERS = 20 
MAX_WICKETS = 11

def score():
    global runs, wickets, balls, overs
    if overs >= MAX_OVERS:
        print("Match Over!")
        return
    if wickets >= MAX_WICKETS:
        print("Match Over!.")
        return

    run = int(input("Total Runs : "))
    wicket = int(input("Total Wicket : "))
    ball = int(input("Total Ball : "))
    
    runs = runs + run  
    wickets = wickets + wicket

    for i in range(ball):
        balls = balls + 1
        if balls == 6:
            overs = overs + 1
            balls = 0

        if overs >= MAX_OVERS or wickets >= MAX_WICKETS:
            print("Match Over!")
            break
    
    print(f"Total Score : {runs}/{wickets} in {overs}.{balls} overs")

def show_score():
    print("\n========== SCOREBOARD ==========")
    print(f"Score : {runs}/{wickets}")
    print(f"Overs : {overs}.{balls} / {MAX_OVERS}")
    print("================================\n")

def menu():
    while True:
        if overs >= MAX_OVERS or wickets >= MAX_WICKETS:
            print("\nMatch Over!")
            show_score()
            break
            
        print("------ T20 SCORE ------")
        print("1. Score - Run, Wicket, Ball")
        print("2. Show Score")
        print("3. Exit")
        
        choice = int(input("Enter your choice: "))
        
        if choice == 1:
            score()
        elif choice == 2:
            show_score()
        elif choice == 3:
            print("Match Over!")
            break
        else:
            print("Invalid choice!")
menu()
