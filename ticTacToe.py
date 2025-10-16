class TicTacToe:
    def __init__(self):
        self.running = True
        self.data = ['-' for i in range(9)]
        user = True

        while self.running:
            self.showWindow(self.data)
            position = input("Position (e.g. a1) ").lower()
            if not self.checkPosition(position):
                continue
            else:
                if user:
                    self.data = self.insertPosition(position, 'x')
                    user = False
                else:
                    self.data = self.insertPosition(position, 'o')
                    user = True
                if self.checkIfWin(self.data):
                    self.showWindow(self.data)
                    print('GAME OVER')
                    self.running = False

    def checkPosition(self, position):
        if len(position) != 2:
            print('Please provide a position with a letter and digit like a1')
            return False
        elif not position[0].isalpha() or not position[1].isdecimal():
            print('You have not provided first position as a letter or second position as a number')
            return False
        elif position[0] not in ['a','b','c'] or position[1] not in ['1','2','3']:
            print('The position is out of possible range')
            return False
        else:
            return True
    
    def insertPosition(self, position, xo):
        board = [['-' for i in range(3)] for j in range(3)]
        indexes = {'1': 0,'2': 1,'3': 2,'a': 0,'b': 1,'c': 2}
        position = [char for char in position]
        board[indexes[position[0]]][indexes[position[1]]] = xo
        windowValues = [value for row in board for value in row]
        for index, (value, value2) in enumerate(zip(self.data, windowValues)):
            if value == '-' and value2 != '-':
                self.data[index] = value2
        return self.data
    
    def checkIfWin(self, data):
        if data[0:3].count('x') == 3 or data[3:6].count('x') == 3 or data[6:9].count('x') == 3 or data[::4].count('x') == 3 or data[2:7:2].count('x') == 3 or data[::3].count('x') == 3 or data[1::3].count('x') == 3 or data[2::3].count('x') == 3:
            print('X WINS!')
            return True
        elif data[0:3].count('o') == 3 or data[3:6].count('o') == 3 or data[6:9].count('o') == 3 or data[::4].count('o') == 3 or data[2:7:2].count('o') == 3 or data[::3].count('o') == 3 or data[1::3].count('o') == 3 or data[2::3].count('o') == 3:
            print('O WINS!')
            return True
        elif data.count('-') == 0:
            print('DRAW!')
            return True
        else:
            return False
    
    def showWindow(self, windowValues):
        window = '''
    a  | {} | {} | {} |
       -------------
    b  | {} | {} | {} |
       -------------
    c  | {} | {} | {} |
    
         1   2   3
    '''.format(*windowValues)
        print(window)

a = TicTacToe()
