class CountSquares:

    def __init__(self):
        self.h = {}

    def add(self, point: List[int]) -> None:
        temp = (point[0], point[1])
        if temp not in self.h: self.h[temp] = 0
        self.h[temp] += 1

    def count(self, point: List[int]) -> int:
        res = 0
        temp = (point[0], point[1])
        for k, v in self.h.items():
            if abs(k[0] - point[0]) == abs(k[1] - point[1]) and abs(k[1] - point[1]) != 0:
                others = [(k[0], point[1]), (point[0], k[1])]
                exist = others[0] in self.h and others[1] in self.h
                if exist:
                    hp = 0 if temp not in self.h else self.h[temp]
                    res += self.h[others[0]] * self.h[others[1]] * v * (1)

        return res
