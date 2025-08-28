class Ship:

  def __init__(self,name,size,icon):
    self.name = name 
    self.size = size
    self.icon = icon
    self.hp = size
  
  def __str__(self):
    return f"{self.name} ({self.size})({self.icon} )"

  #T"""he aircraft carrier (five squares long) The battleship (four squares long) The cruiser (three squares long) The submarine (three squares long, same as the cruiser) The destroyer (two squares long)"""

class Carrier(Ship):
  def __init__(self):
    super().__init__("Aircraft Carrier",5," 🟥 ")

class Battleship(Ship):
  def __init__(self):
    super().__init__("Battleship",4," 🟧 ")

class Cruiser(Ship):
  def __init__(self):
    super().__init__("Cruiser",3," 🟩 ")

class Submarine(Ship):
  def __init__(self):
    super().__init__("Submarine",3," 🟪 ")

class Destroyer(Ship):
  def __init__(self):
    super().__init__("Destroyer",2," ⬛️ ")

