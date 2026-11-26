from desconto import soma, subtrair, multiplicar, calcular_preco

def test_calcular_preco_sem_desconto():
    assert calcular_preco(150.00, 0) == 150.00

def test_calcular_preco_com_desconto():
    assert calcular_preco(150.00, 20) == 120.00
    assert calcular_preco(99.90, 15) == 84.92

def test_calcular_preco_desconto_total_e_valor_zero():
    assert calcular_preco(150.00, 100) == 0.00
    assert calcular_preco(0, 25) == 0.00
