import pytest
from app.pagamentos import (
    calcular_desconto,
    aplicar_juros_atraso,
    validar_metodo_pagamento,
    processar_reembolso
)

# MISSÃO 1: Conserto Matemático do Legado

def test_calcular_desconto():
    # Arrange
    valor = 100
    percentual = 10
    
    # Act
    resultado = calcular_desconto(valor, percentual)
    
    # Assert
    assert resultado == 90

def test_aplicar_juros_atraso():
    # Arrange
    valor_pago = 100
    dias_atraso = 5
    dias_ok = 0
    
    # Act
    resultado_com_atraso = aplicar_juros_atraso(valor_pago, dias_atraso)
    resultado_sem_atraso = aplicar_juros_atraso(valor_pago, dias_ok)
    
    # Assert
    # MISSÃO 1 CORRIGIDA: Juros simples de 1% ao dia
    # Cálculo: 100 + (100 * 0.01 * 5) = 100 + 5 = 105.0
    assert resultado_com_atraso == 105.0
    assert resultado_sem_atraso == 100.0

# MISSÃO 4: Cobertura Total de Bifurcação (test_validar_metodo_pagamento)

def test_validar_metodo_pagamento_pix_aceito():
    """Testa se o método PIX é aceito (método válido)."""
    # Arrange
    metodo = "pix"
    
    # Act
    resultado = validar_metodo_pagamento(metodo)
    
    # Assert
    assert resultado is True

def test_validar_metodo_pagamento_cartao_credito_aceito():
    """Testa se cartão de crédito é aceito (método válido)."""
    # Arrange
    metodo = "cartao_credito"
    
    # Act
    resultado = validar_metodo_pagamento(metodo)
    
    # Assert
    assert resultado is True

def test_validar_metodo_pagamento_cartao_debito_aceito():
    """Testa se cartão de débito é aceito (método válido)."""
    # Arrange
    metodo = "cartao_debito"
    
    # Act
    resultado = validar_metodo_pagamento(metodo)
    
    # Assert
    assert resultado is True

def test_validar_metodo_pagamento_boleto_aceito():
    """Testa se boleto é aceito (método válido)."""
    # Arrange
    metodo = "boleto"
    
    # Act
    resultado = validar_metodo_pagamento(metodo)
    
    # Assert
    assert resultado is True

def test_validar_metodo_pagamento_cheque_rejeitado():
    """Testa se cheque é rejeitado (método inválido)."""
    # Arrange
    metodo = "cheque"
    
    # Act
    resultado = validar_metodo_pagamento(metodo)
    
    # Assert
    assert resultado is False

def test_validar_metodo_pagamento_transferencia_rejeitada():
    """Testa se transferência é rejeitada (método inválido)."""
    # Arrange
    metodo = "transferencia"
    
    # Act
    resultado = validar_metodo_pagamento(metodo)
    
    # Assert
    assert resultado is False

def test_validar_metodo_pagamento_case_insensitive():
    """Testa se a validação é case-insensitive (maiúsculas/minúsculas)."""
    # Arrange
    metodo_maiuscula = "PIX"
    metodo_mista = "CartAo_CrEdito"
    
    # Act
    resultado_maiuscula = validar_metodo_pagamento(metodo_maiuscula)
    resultado_mista = validar_metodo_pagamento(metodo_mista)
    
    # Assert
    assert resultado_maiuscula is True
    assert resultado_mista is True

# MISSÃO 3: Valores de Fronteira no Reembolso (test_processar_reembolso)

def test_processar_reembolso_valor_valido():
    """Testa reembolso válido com valor menor que o pago."""
    # Arrange
    valor_pago = 100.00
    valor_reembolso = 50.00
    saldo_esperado = 50.00
    
    # Act
    resultado = processar_reembolso(valor_pago, valor_reembolso)
    
    # Assert
    assert resultado == saldo_esperado

def test_processar_reembolso_valor_exato():
    """Teste de Valor Limite: reembolso bate exato no centavo do valor pago."""
    # Arrange
    valor_pago = 200.00
    valor_reembolso = 200.00  # Caso de Valor Limite
    saldo_esperado = 0.00
    
    # Act
    resultado = processar_reembolso(valor_pago, valor_reembolso)
    
    # Assert
    assert resultado == saldo_esperado

def test_processar_reembolso_valor_estoura_fronteira():
    """Teste de Valor Limite: reembolso estoura a linha de fronteira em R$ 1.00."""
    # Arrange
    valor_pago = 100.00
    valor_reembolso = 101.00  # Caso de Valor Limite - estoura fronteira
    resultado_esperado = -1  # Devolução irregular
    
    # Act
    resultado = processar_reembolso(valor_pago, valor_reembolso)
    
    # Assert
    assert resultado == resultado_esperado

def test_processar_reembolso_valor_muito_maior():
    """Testa reembolso inválido com valor muito maior que o pago."""
    # Arrange
    valor_pago = 50.00
    valor_reembolso = 150.00
    resultado_esperado = -1
    
    # Act
    resultado = processar_reembolso(valor_pago, valor_reembolso)
    
    # Assert
    assert resultado == resultado_esperado
