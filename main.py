"""
Module définissant une fonction isprime() déterminant si un
nombre est premier ou non. La fonction est appelée sur les 
100 premiers entiers.
"""

from math import sqrt
import doctest

#### Fonction secondaire


def isprime(p):
    """
    Renvoie True si le nombre entier passé en paramètre est premier,
    renvoie False sinon.

    >>> isprime(0)
    False

    >>> isprime(1)
    False

    >>> isprime(2)
    True

    >>> isprime(11)
    True

    >>> isprime(12)
    False
    """
    if p<= 1:
        return False
    for i in range(2, int(sqrt(p)+1)):
        if p%i==0:
            return False
    return True

#### Fonction principale


def main():
    """
    Permet de tester la fonction isprime pour les 100 premiers nombres.
    """

    # vos appels à la fonction secondaire ici

    for n in range(100):
        if isprime(n):
            print(n, end=", ")

    print()


if __name__ == "__main__":
    main()
    doctest.testmod()
