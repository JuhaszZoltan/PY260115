class Diak:
  def __init__(self, sor:str):
    v:list[str] = sor.strip().split(' ')
    self.vezeteknev:str = v[0]
    self.keresztnev:str = v[1]
    self.magassag:int = int(v[2])
    self.suly:float = float(v[3].replace(',', '.'))
    self.nem:bool = True if v[4] == 'fiú' else False

# the class is a template for an object