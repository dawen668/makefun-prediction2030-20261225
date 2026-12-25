import os

LINE = "By 2030 my fridge orders milk, my mirror judges my outfit, and I still ask both what's for dinner like they owe me rent."


def main():
    os.makedirs('/output', exist_ok=True)
    open('/output/entry.txt', 'w', encoding='utf-8').write(LINE + '\n')


if __name__ == '__main__':
    main()
