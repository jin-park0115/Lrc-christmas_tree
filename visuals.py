import random
import os

class Visuals:
    def __init__(self):
        self.tree_base = [
            "        * ",
            "       *** ",
            "      ***** ",
            "     ******* ",
            "    ********* ",
            "   *********** ",
            "  ************* ",
            " *************** ",
            "*****************",
            "       |||       ",
            "       |||       "
        ]
        self.ornaments = ['o', '+', '*', '★', '@', ' ']
        self.snow_layers = []

    def clear(self):
        os.system('cls' if os.name == 'nt' else 'clear')
        print('\033[2J\033[H', end='')

    def get_decorated_tree(self):
        decorated = []
        for line in self.tree_base:
            # 트리 잎 부분(*)에만 반짝이 효과 적용
            new_line = ""
            for char in line:
                if char == '*':
                    # 15% 확률로 다른 장식으로 변함 (반짝임 효과)
                    if random.random() < 0.15:
                        new_line += random.choice(self.ornaments)
                    else:
                        new_line += '*'
                else:
                    new_line += char
            decorated.append(new_line)
        return decorated

    def update_snow(self):
        # 눈 밀도를 살짝 낮춰서 더 깔끔하게 표현
        new_snow = "".join(random.choice(['*', '•', '·', ' ']) if random.random() < 0.1 else " " for _ in range(40))
        self.snow_layers.insert(0, new_snow)
        if len(self.snow_layers) > 8: # 눈이 쌓이는 높이
            self.snow_layers.pop()
        return self.snow_layers