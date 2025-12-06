from os import system


def cls_screen():
    system('cls')

def banner_mid(text):
    from os import get_terminal_size
    x,y = get_terminal_size()
    print(f'\033[{int(x/4)}C '+f'—'*(int(x/2)))
    print('*'+f'\033[{int(((x-len(text))/2)-1)}C{text}'+f'\033[{x}C*', sep="")
    print(f'\033[{int(x/4)}C '+f'—'*(int(x/2)))

# bnner_mid('haroldo hahahahhahah')