import random

players = []
table = []
cells = []

#各プレイヤーを定義するクラス
class Player:
  def __init__(self, name, coin):
    self.name = name
    self.coin = coin
    self.bets = {}
    self.reset_table()

  def set_bet_coin(self, bet_coin, bet_cell):
    self.coin -= bet_coin
    self.bets[bet_cell] = bet_coin
    print(self.name + 'は ' + str(bet_coin) + 'コイン を ' + bet_cell + ' にBETしました。')

  def reset_table(self):
    for cell in table:
      self.bets.update({cell.name: 0})


#人間のプレイヤーを定義するクラス
class Human(Player):
  def __init__(self, name, coin):
    super().__init__(name, coin)

  def bet(self):
    if self.coin >= 99:
      max_bet_coin = 99
    else:
      max_bet_coin = self.coin
    bet_message = '何枚BETしますか？：(1-' + str(max_bet_coin) + ')'
    bet_coin = input(bet_message)
    while not self.enable_bet_coin(bet_coin, max_bet_coin):
      bet_coin = input(bet_message)

    bet_message = 'どこにBETしますか？：(R,B,1-8)'
    bet_cell = input(bet_message)
    while not self.enable_bet_cell(bet_cell):
      bet_cell = input(bet_message)
 
    super().set_bet_coin(int(bet_coin), bet_cell)

  def enable_bet_coin(self, string, max_bet_coin):
    if string.isdigit():
      number = int(string)
      if number >= 1 and number <= max_bet_coin:
        return True
      else:
        return False
    else:
      return False

  def enable_bet_cell(self, string):
    if string.isdigit():
      number = int(string)
      if number >= 1 and number <= 8:
        return True
      else:
        return False
    else:
      if string == 'R' or string == 'B':
        return True
      else:
        return False


#CPUプレイヤーを定義するクラス
class Computer(Player):
  def __init__(self, name, coin):
    super().__init__(name, coin)

  def bet(self):
    if self.coin >= 99:
      max_bet_coin = 99
    else:
      max_bet_coin = self.coin
    bet_coin = random.randint(1, max_bet_coin)

    bet_cell_number = random.randint(0, len(cells) - 1)
    bet_cell = cells[bet_cell_number]
    super().set_bet_coin(bet_coin, bet_cell)


#賭けるテーブルを定義するクラス
class Cell:
  def __init__(self, name, rate, color):
    self.name = name
    self.rate = rate
    self.color = color


#テーブルの表示色を定義するクラス
class ColorBase:
  BLACK = '\033[30m'
  RED = '\033[31m'
  GREEN = '\033[32m'
  END = '\033[0m'


#賭けるテーブルのセルを用意する関数
def set_cells():
  global cells
  cells = []
  for cell in table:
    cells.append(cell.__dict__['name'])


#各プレイヤーのインスタンス
def create_players():
  global players
  human = Human('MY', 500)
  computer1 = Computer('C1', 500)
  computer2 = Computer('C2', 500)
  computer3 = Computer('C3', 500)
  players = [human, computer1, computer2, computer3]


#各プレイヤーを賭けさせる関数
def bet_players():
  for player in players:
    player.bet()


#当たりセルを判定する関数
def check_hit():
  hit_cell_number = random.randint(0, len(cells) - 1)
  hit_cell = cells[hit_cell_number]
  print('選ばれたのは「' + hit_cell + '」')
  for player in players:
    if player.bets[hit_cell] >= 1:
      win_player(player, hit_cell_number)


#勝利プレイヤーを判定する関数
def win_player(player, hit_cell_number):
  hit_cell = cells[hit_cell_number]
  win_coin = player.bets[hit_cell] * table[hit_cell_number].rate
  player.coin += win_coin
  print(player.name + 'は当たり ' + str(win_coin) + 'コインを獲得しました。')


#プレイヤーの持ちコインを表示する関数
def show_coin():
  message = '[持ちコイン] '
  for player in players:
    message += player.name + ':' + str(player.coin) + ' / '
  print(message)


#賭けるテーブルのセッティングを行う関数
def create_table():
  table.append(Cell('R', 8, 'red'))
  table.append(Cell('B', 8, 'black'))
  table.append(Cell('1', 2, 'red'))
  table.append(Cell('2', 2, 'black'))
  table.append(Cell('3', 2, 'red'))
  table.append(Cell('4', 2, 'black'))
  table.append(Cell('5', 2, 'red'))
  table.append(Cell('6', 2, 'black'))
  table.append(Cell('7', 2, 'red'))
  table.append(Cell('8', 2, 'black'))


#賭けるテーブルを表示する関数
def show_table():
  row = green_bar() + '____' + green_bar()
  for player in players:
    row += player.name + green_bar()
  print(row)
 
  for cell in table:
    row = green_bar() + color(cell.color, cell.name + '(x' + str(cell.rate) + ')') + green_bar()
    for player in players:
      row += str(player.bets[cell.name]).zfill(2) + green_bar()
    print(row)


#賭けられたテーブルをリセットする関数
def reset_table():
  for player in players:
    player.reset_table()


#賭けるテーブルの色を設定する関数
def color(color_name, string):
  if color_name == 'red':
    return ColorBase.RED + string + ColorBase.END
  elif color_name == 'green':
    return ColorBase.GREEN + string + ColorBase.END
  else:
    return string

def green_bar():
  return color('green', '｜')


#各ゲームを行う前の操作をまとめた関数
def initialize():
  create_table()
  create_players()
  set_cells()


#各ゲームを行う関数
def play_once():
  reset_table()
  bet_players()
  show_table()
  check_hit()
  show_coin()


#ゲーム全体の終了を判定する関数
def is_game_end():
  for player in players:
    if player.coin <= 0:
      return True
  return False

def game_end():
  for player in players:
    if player.coin <= 0:
      print(player.name + 'のコインがなくなったためゲームを終了します。')


#ゲーム全体をプレイする関数
def play():
  initialize()
  show_coin()
  while not is_game_end():
    play_once()
  else:
    game_end()

play()