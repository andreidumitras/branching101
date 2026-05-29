from numbers import Complex


class Complex:
    def __init__(self, re: int,im:int)-> None:
        self.re=re
        self.im=im

    def __str__(self)->str:
        return f"({self.re},{self.im})"
    def __add__(self,other)->Complex:
        return Complex(self.re + other.re, self.im + other.im)



