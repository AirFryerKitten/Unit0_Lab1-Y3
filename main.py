#Jonas York
#U0 L1 
#Making the hit game Battleship in Python

import os

from board import *
from ship import *
import time

def rules():
  input("""Listen up Captain there is a lot to go over. We are playing a war game of BATTLESHIP today. 
  This will require you to place 5 of our ships: Aircraft Carrier, a Battleship, a Cruiser, a Submarine, and a Destroyer.
  the enemy will also have a navy of these 5 ships. Any time I ask you to choose a tile please answer me with a letter on the board followed by number on the board (example: A0)
  Both sides will take turns firing missiles. Our systems will track our hits ( 🤯  ) and misses ( ⬜️  ). Press Enter when you are ready. """)

def displayBoard(P_B,C_B,c_ships):
  os.system("clear")
  print("YOUR BOARD".center(50,"~"))
  print(P_B)
  print("".center(50,"~"))
  print("\n\n")
  print("ENEMY BOARD".center(50,"~"))
  print(C_B)
  print("".center(50,"~"))
  print("\n")
  print("Our radars our picking up the following ships:", end = " ")
  for ship in c_ships:
    print(ship, end = " ")
  print("")
  print("HIT: 🤯 \nMiss: ⬜️ ")


def gameplayLoop():
  gameLoop = True

  P_B = Board(True)
  C_B = Board(False)
  p_ships = [Carrier(),Battleship(),Cruiser(),Submarine(),Destroyer()]
  c_ships = [Carrier(),Battleship(),Cruiser(),Submarine(),Destroyer()]
  turn = 0 

  for ship in p_ships:
    print(P_B)
    P_B.placeShip(ship)
    os.system("clear")

  for ship in c_ships:
    C_B.placeShip(ship)
  
  displayBoard(P_B,C_B,c_ships)

  while gameLoop:
    
    if turn % 2 == 0: #Player turn 
      displayBoard(P_B,C_B,c_ships)
      P_B.attack(C_B)
      for ship in c_ships:
        if ship.hp == 0:
          print(f"WE SUNK THEIR {ship.name.upper()}")
          time.sleep(1)
          c_ships.remove(ship)
      if len(c_ships) == (0):
        playerWin()
        gameLoop = False
      else:
        turn += 1
    
    elif turn % 2 == 1: #Com turn
      C_B.attack(P_B)
      for ship in p_ships:
        if ship.hp == 0:
          print(f"THEY SUNK OUR {ship.name.upper()}")
          time.sleep(1)
          p_ships.remove(ship)
      if len(p_ships) == (0):
        comWin()
        gameLoop = False
      else:
        turn += 1      
      

def playerWin():
  print("Good job Captain, We got all of the enemy ships!")

def comWin():
  print("Captain, you may want to hit the books again.")

def main():

  rules()

  gameplayLoop()

if __name__ == "__main__":
  main()




