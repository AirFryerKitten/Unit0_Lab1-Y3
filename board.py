from ship import *
import random
import time

class Board:

  class Tile:

    def __init__(self):
      self.ship_flag = False #Flag if there is ship
      self.been_shot = False #Flag if this tile has been hit with a missile
      self.ship = None
  
    def __str__(self):
      return " 🟦 "

    def __repr__(self):
      return str(self)
  
######################################################################################## 

  def __init__(self, player=False):
    self.board = self.boardSetup()
    self.player = player #True or false to see if we display ships 
  
  def __str__(self):

    board = "  "
    for num in range(10):
      board = board + f" {num} " 
    board = board + "\n  "
    board = board + "".center(30,"-")
    board = board + "\n"
    num = 65

    for row in self.board:
      row_string = f"{str(chr((num)))}|"
      for tile in row:
        if tile.ship_flag and tile.been_shot:
          row_string = row_string + " 🤯 " 
        elif tile.ship_flag and not(tile.been_shot) and self.player:
          row_string = row_string + tile.ship.icon 
        elif not(tile.ship_flag) and tile.been_shot:
          row_string = row_string + " ⬜️ "
        else:
          row_string = row_string + str(tile)
      board = board + row_string + "\n"
      num += 1 
    return board
  

  def boardSetup(self):
    board = [] 
    for i in range(10):
      row = []
      for g in range(10):
        row.append(self.Tile())
      board.append(row)

    return board 

  def placeShip(self,ship):
    softlock_status = True # This is used for a very niche case where player or com chooses a spot that collides with two ships making a softlock. aka you cant go horizontal or vertical cause of ships
    while softlock_status:
      input_status = True
      while input_status:
        if self.player:
          try:
            p_input = input(f"Where do you want to place your {ship}? >")
            if len(p_input) != 2 or int(p_input[1]) > 9 or int(p_input[1]) < 0 or ord(p_input[0].upper()) > 74 or ord(p_input[0].upper()) < 65:
              print("Sorry Captain but I don't think we can do that.")
            else:
              print("Okay Cap!")
              time.sleep(0.5)
              x = int(p_input[1])
              y = int(ord(p_input[0].upper())-65)
              input_status = False
          except:  
            print("Sorry Captain but I don't think we can do that.")

    #com pick spot
        else:
          x = random.randint(0,9)
          y = random.randint(0,9)
          input_status = False

      second_input_status = True
      softlock_check = 2

      if self.player: 
        try: 
          p_input = input('Do you want to place the ship horizontal (H) or Vertical (V)? > ').upper()
        except:
          print("Sorry Captain but I don't think we can do that.")
      else:
        p_input = random.choice(["H","V"])
      if len(p_input) != 1:
        print("Sorry Captain but I don't think we can do that.")

      elif p_input == "H": #across 
        temp_x = x
        no_ship = True #checks if we bumped into a ship 
        try:
          for i in range(ship.size):
            if self.board[y][temp_x].ship_flag == True:
              no_ship = False
            if i+1 != ship.size:
              temp_x +=1
          if no_ship:
            if self.player:
              print("Ok Cap!")
              time.sleep(0.5)
            for g in range(ship.size):
              self.board[y][x].ship = ship
              self.board[y][x].ship_flag = True
              if g+1 != ship.size:
                x += 1
            second_input_status = False
            softlock_status = False
          else:
            if self.player:
              print("Sorry Captain but I don't think we can do that.")
        except:
          if self.player:
            print("Sorry Captain but I don't think we can do that.")

      elif p_input == "V": #down
        temp_y = y
        no_ship = True #checks if we bumped into a ship 
        try:
          for i in range(ship.size):
            if self.board[temp_y][x].ship_flag == True:
              no_ship = False
            if i+1 != ship.size:
              temp_y +=1
          if no_ship:
            if self.player:
              print("Ok Cap!")
            for g in range(ship.size):
              self.board[y][x].ship = ship
              self.board[y][x].ship_flag = True
              if g+1 != ship.size:
                y += 1
            second_input_status = False
            softlock_status = False
          else:
            if self.player:
              print("Sorry Captain but I don't think we can do that.")
        except:
          if self.player:
            print("Sorry Captain but I don't think we can do that.")
      else:
        print("Sorry Captain but I don't think we can do that.")

  def attack(self,other):

    attack_status = True
    while attack_status:
      input_status = True

      if self.player:
        while input_status:
          try:  
            p_input = input("Where do you want to attack? >")
            if len(p_input) != 2 or int(p_input[1]) > 9 or int(p_input[1]) < 0 or ord(p_input[0].upper()) > 74 or ord(p_input[0].upper()) < 65:
              print("Sorry Captain but I don't think we can do that.")
            else:
              print("Okay Cap!")
              x = int(p_input[1])
              y = int(ord(p_input[0].upper())-65)
              input_status = False
          except:
            print("Sorry Captain but I don't think we can do that.")

      else:
        x = random.randint(0,9)
        y = random.randint(0,9)
      
      tile = other.board[y][x]

      if tile.been_shot:

        if self.player:
          print("We already shot there!")

      else:

        if tile.ship_flag:
          print("HIT")
          time.sleep(0.75)
          tile.ship.hp -= 1
          tile.been_shot = True
          attack_status = False
        else:
          print("MISS!")
          time.sleep(0.75)
          tile.been_shot = True
          attack_status = False

