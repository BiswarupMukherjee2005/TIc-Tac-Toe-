import random as r 
def printboard(x,o):
    p_0='X' if x[0] else ('O' if o[0] else 0)
    p_1='X' if x[1] else ('O' if o[1] else 1)
    p_2='X' if x[2] else ('O' if o[2] else 2)
    p_3='X' if x[3] else ('O' if o[3] else 3)
    p_4='X' if x[4] else ('O' if o[4] else 4)
    p_5='X' if x[5] else ('O' if o[5] else 5)
    p_6='X' if x[6] else ('O' if o[6] else 6)
    p_7='X' if x[7] else ('O' if o[7] else 7)
    p_8='X' if x[8] else ('O' if o[8] else 8)
    print(f" {p_0} | {p_1} | {p_2} ") 
    print(f"---|---|---")
    print(f" {p_3} | {p_4} | {p_5} ") 
    print(f"---|---|---")
    print(f" {p_6} | {p_7} | {p_8} ") 

def sum(x,y,z):
    return x+y+z

def win(x,o):
    # x_win=[[0,1,2],[4,5,6],[6,7,8],[0,3,6],[1,4,7],[2,5,8],[0,4,8],[2,4,6]]
    win=[[0,1,2],[4,5,6],[6,7,8],[0,3,6],[1,4,7],[2,5,8],[0,4,8],[2,4,6]]

    for l in win :
        if sum(x[l[0]],x[l[1]],x[l[2]])==3:
            print("X won the game :)")
            return 1
        if sum(o[l[0]],o[l[1]],o[l[2]])==3:
            print("O won the game :)")
            return 0
    return -1

print("WELCOME TO TIC-TAC-TOE")
while True :
    x_position=[0,0,0,0,0,0,0,0,0]
    o_position=[0,0,0,0,0,0,0,0,0]
    #1 for X and 0 for O
    turn=1
    c=0
    print(''' WHAT YOU WANT TO PLAY -
                    1. WITH COMPUTER
                    2. WITH FRIEND ''' )
    choice=int(input("Enter your choice : "))
    if choice == 1:
        c=0
        while c<10:
            l=[0,1,2,3,4,5,6,7,8]
            printboard(x_position,o_position)
            z=win(x_position,o_position)  
            if z!=-1:
                break  
            if c==9:
                break
            print(''' 
                        X -> for the player
                        O -> for the computer ''')
            if turn == 1 :
                print("X's Chance :-") 
                value=int(input("Please enter a value :"))
                l.remove(value)
                x_position[value]=1
                turn-=1
            else:
                print("O's Chance :-") 
                value=r.choice(l)
                l.remove(value)
                o_position[value]=1
                turn+=1
            c+=1
                    
    elif choice == 2:
        c=0
        while c<10:
            printboard(x_position,o_position)
            z=win(x_position,o_position)  
            if z!=-1:
                break  
            if c==9:
                break
            if turn == 1 :
                print("X's Chance :-") 
                value=int(input("Please enter a value :"))
                x_position[value]=1
                turn-=1
                
            else:
                print("O's Chance :-") 
                value=int(input("Please enter a value :"))
                o_position[value]=1
                turn+=1
            c+=1
    else:
        print("YOUR CHOICE IS INVALID !! PLEASE ENTER A VALID OPTION ")

    print(" DO YOU WANT TO PLAY AGAIN !? (Y/N)")
    s=input("Enter (Y/N) :")
    if s.upper()=='Y':
        continue
    else:
        break


    

