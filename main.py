import random
from pathlib import Path

def load_word(path = "words.txt"):
    file = Path(__file__).parent/path
    if file.exists():
        with open(file, encoding = "utf-8") as f:        
            words = [line.strip().lower() for line in f if f]
        return [word for word in words if len(word)==5]

def score(guess,answer):
    res = ['-']*5
    left = {}
    for g,a in zip(guess,answer):
        if a != g:
            left[a] = left.get(a,0) + 1
    for i in range (len(answer)):
        if answer[i] == guess[i]:
            res[i]='G'
        elif guess[i] in left and left[guess[i]] > 0:
                res[i]='Y'
                left[guess[i]] -= 1
    return ''.join(res) 
def color(mark,guess):
    for i in range(len(guess)):
        if mark[i]=='G':
            print(f"\u001b[32m{guess[i]}",end='')
        elif mark[i]=='Y':
            print(f"\u001b[33m{guess[i]}",end='')
        else:
            print(f"\u001b[90m{guess[i]}",end='')
    print("\u001b[0m")

if __name__=="__main__":
    words = load_word()
    answer = random.choice(words)
    check = False
    turn = 0
    while turn < 6:
        guess = input("> ")
        guess = guess.strip().lower()
        if len(guess)==5:
            turn += 1
            mark = score(guess,answer)
            color(mark,guess)
            print()
            if guess == answer:
                print('You win')
                check = True
                break
        else:
            continue
    if not check:
        print('You lose')
            


