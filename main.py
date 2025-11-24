'''board = ['-', '-', '-',
         '-', '-', '-',
         '-', '-', '-']
gameplay = [1, 0, 1, 0, 1, 0, 1, 0, 1]
def display_board():
    print(board[0] + '|' + board[1] + '|' + board[2])
    print(board[3] + '|' + board[4] + '|' + board[5])
    print(board[6] + '|' + board[7] + '|' + board[8])
def win_check():
    # Row Check
    for i in range(7):
        if board[i] is board[i+1] is board[i+2] == 'X':
            print('You win')
            return True
        if board[i] is board[i+1] is board[i+2] == 'O':
            print('You win')
            return True

    # Column Check
    for i in range(3):
        if board[i] is board[i+3] is board[i+6] == 'X':
            print('You win')
            return True
        if board[i] is board[i+3] is board[i+6] == 'O':
            print('You win')
            return True

    # Diagonal Check
    dia = 0
    if board[dia] is board[dia+4] is board[dia+8] == 'X':
        print('You win')
        display_board()
        return True
    elif board[dia] is board[dia+4] is board[dia+8] == 'O':
        print('You win')
        display_board()
        return True
    dia = 2
    if board[dia] is board[dia+2] is board[dia+4] == 'X':
        print('You win')
        display_board()
        return True
    elif board[dia] is board[dia+2] is board[dia+4] == 'O':
        print('You win')
        display_board()
        return True
def play_game():
    i = 0
    if gameplay[i] == 1:
        board[val] = 'X'
        gameplay.pop(i)
        win = win_check()
        if win is True:
            return True
        else:
            display_board()
            inval()
    else:
        board[val] = 'O'
        gameplay.pop(i)
        win = win_check()
        if win is True:
            return True
        else:
            display_board()
            inval()
def inval():
    global val
    val = int(input('Choose the values from 0 to 8'))
    try:
        if val<=8 and val>=0:
            for item in range(9):
                if item == val:
                    win = play_game()
                    if win is True:
                        break
                    break
        else:
            print('Enter Valid Input!!!!')
            inval()

    except TypeError:
        print('Enter Valid Input!!!!')
        inval()
display_board()
inval()'''

board = [' ' for i in range(10)]


def insertLetter(letter, index):
    board[index] = letter


def spaceIsFree(index):
    return board(index) == ' '


def printBoard(board):
    print('   |   |')
    print(' ' + board[1] + ' | ' + board[2] + ' | ' + board[3])
    print('   |   |')
    print('-----------')
    print('   |   |')
    print(' ' + board[4] + ' | ' + board[5] + ' | ' + board[6])
    print('   |   |')
    print('-----------')
    print('   |   |')
    print(' ' + board[7] + ' | ' + board[8] + ' | ' + board[9])
    print('   |   |')


def isWinner(bord, wi):
    return (bord[7] == wi and bord[8] == wi and bord[9] == wi) or (bord[4] == wi and bord[5] == wi and bord[6] == wi) or (
                bord[1] == wi and bord[2] == wi and bord[3] == wi) or (bord[1] == wi and bord[4] == wi and bord[7] == wi) or (
                       bord[2] == wi and bord[5] == wi and bord[8] == wi) or (
                       bord[3] == wi and bord[6] == wi and bord[9] == wi) or (
                       bord[1] == wi and bord[5] == wi and bord[9] == wi) or (bord[3] == wi and bord[5] == wi and bord[7] == wi)


def playerMove():
    moveOn = True
    while moveOn:
        move = input('Please select a position to place an x (1-9): ')
        try:
            move = int(move)
            if move > 0 and move < 10:
                if spaceIsFree(move):
                    moveOn = False
                    insertLetter('X', move)
                else:
                    print('Sorry, this space is occupied!')
            else:
                print('Please type a number within the range!')
        except:
            print('Please type a number!')


def playerMove2():
    moveOn = True
    while moveOn:
        move = int(input('Please select a position to place an  (1-9): '))
        try:
            if move > 0 and move < 10:
                if spaceIsFree(move):
                    moveOn = False
                    insertLetter('o:', move)
                else:
                    print('Sorry, this space is occupied!:')
            else:
                print('Please type a number within the range!:')
        except:
            print('Please type a number!')


def selectRandom(li):
    import random
    ln = len(li)
    r = random.randrange(0, ln)
    return li[r]


def isBoardFull(board):
    if board.count(' ') > 1:
        return False
    else:
        return True
def main():
    print('Welcome to Tic Tac Toe!')
    printBoard(board)

    while not (isBoardFull(board)):
        if not (isWinner(board, 'O')):
            playerMove()
            printBoard(board)
        else:
            print('Sorry, O\'s won this time!')
            break
        if not (isWinner(board, 'X')):
            playerMove2()
            printBoard(board)
        else:
            print('X\'s won this time! Good Job!')
            break

    if isBoardFull(board):
        print('Tie Game!')


while True:
    answer = input('Do you want to play again? (Y/N)')
    if answer== 'y' or answer== 'yes':
        board = [' ' for x in range(10)]
        print('-----------------------------------')
        main()
    else:
        break

