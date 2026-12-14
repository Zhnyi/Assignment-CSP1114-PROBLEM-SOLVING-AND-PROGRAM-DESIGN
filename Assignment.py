#DEF part for groupmembers
def breaking_line():
    print("*" * 100)

def group_members(no,id,name, contributions):
    print(f" MEMBER_{no}_ID: {id}, MEMBER_{no}_NAME: {name}")
    print(f" MEMBER_{no}_{contributions}")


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

draw_goblin()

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
#DEF for function part



#--------------------------------------------------------------------------------------------#
#Intro part 
breaking_line()
print(" Course: CSP1114 PROBLEM SOLVING AND PROGRAM DESIGN ")
print(" Lecture / Lab Section: TC2L / TL6L ")
print(" Trimester: 2630 ")
print(" Group Number (from eBwise): 9")
breaking_line()

group_members("1", "262FC2622Y", "Chow Zhen Yi", "Coding Part")

breaking_line()

group_members("2", "262FC2622Y", "Chow Zhen Yi", "Coding Part")

breaking_line()

group_members("3", "262FC2622Y", "Chow Zhen Yi", "Coding Part")

breaking_line()

draw_goblin()
