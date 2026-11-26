from calcu1 import soma, subtrair, multiplicar

def test_soma():
    assert soma(2, 3) == 5

def test_subtrair_positivos():
    assert subtrair(10, 4) == 6

def test_multiplicar_positivos_e_negativos():
    assert multiplicar(3, 5) == 15
    assert multiplicar(-3, 5) == -15
    assert multiplicar(-3, -5) == 15

