import random

#DEF part for groupmembers
def breaking_line():
    print("*" * 100)

def group_members(no,id,name, contributions):
    print(f" MEMBER_{no}_ID: {id}, MEMBER_{no}_NAME: {name}")
    print(f" MEMBER_{no}_{contributions}")

#--------------------------------------------------------------------------------------------#
#Part for player stats 
player_base_LVL = 1
player_base_HP = 100
player_base_ATK = 20
player_base_DEF = 15
player_base_SPD = 15
player_crit_chance = 5
player_buff1 = 1.4
player_buff2 = 1.2
player_crit_state = False
player_atk_random = None

#--------------------------------------------------------------------------------------------#
#Part for enemy stats
enemy_name = ["Goblin", "Orc"]
enemy_base_LVL = [1, 3]
enemy_base_HP = [50, 120]
enemy_base_ATK = [10, 18]
enemy_base_DEF = [5, 10]
enemy_base_SPD = [10, 7]
enemy_crit_chance = [2, 5]
enemy_buff1 = [1, 1]
enemy_atk_random = [None, None]

#--------------------------------------------------------------------------------------------#
#DEF part for text-based drawing 
def draw_goblin():
    d_goblin = r"""
       \|/
   |\ /   \ /|
     \(ò_ó)/
      \|v|/
    / |___| \
   O  |   |  \
       / \
     _/   \_
    """

    print(d_goblin)

#draw_goblin()

#--------------------------------------------------------------------------------------------#
#testing text-based drawing part will be deleted soon
def testing1():
    test1 = r""" 
                                                                                       
                                          .                                         
                                         ;;.;.: .        .;                         
                           .+:...    .:++     :;;:.   ;+::.                         
                            .+..:+;::+:           :;:;+. :                          
                              :: .;:       .       ;X+.;;                           
                                : .+   ::Xx::;:;+$;:+.:.                            
                               .:xx;;    :x+.. :X+ .+;.                             
                           .:::;: .:;x;   :.+:  +:.x;+;;:                           
                         +  :::;+xXX..+  :x;;;:++;x$+.   ..:                        
                        ++ ;;     x$. ;+;.;   .  ;:  .:::; ;;                       
                        $ +.      x;    +X;.   ;$:       :x x                       
                  ..   ::;.       .+      x+;:;;x         :+..                      
                  ;;x;:+ :;       .++;        :xX        .:; .:                     
                    .+x   .;     +;   :;+;;.::.  +:     .+:.:..x++                  
                      ;;;:+;::  +x;;+:....    :;+::+.    ;   ;x;+:;                 
                        ;;;: +;:.;x+.   ... .+x;  .;.     x; x:                   
                             ;;;;::;;:;:.         :;: ::   .  ..                    
                            .+;.:x;: .  x         :; :;                             
                              .+::. ...:          :.;.                              
                                ;++:             ;+:                                
                            ..::::.+;          .xx::;;;::;;.                        
                          .+x:..::;:.               .::..::                         
                                                                                                              
    """
    print(test1)

def testing2():
    test2 = r""" 
rer e
rqr3qrqrr 3rqrq
           423r 4q3
        32qe
    """
    print(test2)

def testing3():
    test3 = r""" 
rer e
rqr3qrqrr 3rqrq
           423r 4q3
        32qe
    """
    print(test3)

#testing1()
#testing2()  
#testing3()
#--------------------------------------------------------------------------------------------#
#DEF for calculate dmg function part
#Crit attack doesnt calculate any buff and debuff, it will only calculate base dmg * atk_random * 1.5 
def crit_chance_calculate_state_check():
        crit_chance = random.randint(1, 100)
        if crit_chance <= player_crit_chance:
            crit_state = True 
        else:
            crit_state = False
        return crit_state

def atack_random_rate():
        atk_random = random.uniform(0.7, 1.1)
        return atk_random

def calculate_atk_DMG(player_base_ATk, atk_random, crit_state, buff1, buff2):
        if crit_state == True:
            atk_DMG = player_base_ATk * atk_random * 1.7
        else:
            atk_DMG = player_base_ATk * atk_random * buff1 * buff2
        return atk_DMG

def run_calculate_dmg():
        global crit_state, atk_random, atk_DMG
        crit_state = crit_chance_calculate_state_check()
        atk_random = atack_random_rate()
        atk_DMG = calculate_atk_DMG(player_base_ATK, atk_random, crit_state, player_buff1, player_buff2)
        return atk_DMG

run_calculate_dmg() 

#for testing purpose
for i in range(30):
    run_calculate_dmg()
    print(f"Crit State: {crit_state}, Atk Random: {atk_random:.2f}, Atk DMG: {atk_DMG:.2f}")

#defense calculation 

#--------------------------------------------------------------------------------------------#
#DEF for calculate player stats function part

#--------------------------------------------------------------------------------------------#
#Intro part 
breaking_line()
print(" Course: CSP1114 PROBLEM SOLVING AND PROGRAM DESIGN ")
print(" Lecture / Lab Section: TC2L / TL6L ")
print(" Trimester: 2630 ")
print(" Group Number (from eBwise): 9")
breaking_line()

group_members("1", "262FC2622Y", "Chow Zhen Yi", "Damage Calculation and Stats Part")

breaking_line()

group_members("2", "262FC2622Y", "Chow Zhen Yi", "Coding Part")

breaking_line()

group_members("3", "262FC2622Y", "Chow Zhen Yi", "Coding Part")

breaking_line()

draw_goblin()
