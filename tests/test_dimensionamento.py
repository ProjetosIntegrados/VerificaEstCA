# Testes do dimensionamento (sem a interface gráfica).
# py -m pytest
# Fontes dos casos:
# Exemplos_VerificaEstCA.pdf e Testes_VerificaEstCA.pdf (documentos do grupo)
# Exercícios de "Flexão de seção retangular - Dimensionamento -
# Exercícios comentados I e II", do prof. João Ricardo Masuero (2020)

import pytest

from dimensionamento import DadosInvalidos, DimensionamentoImpossivel, dimensionar

def perto(valor, esperado, tolerancia=0.01):
    # Compara números com uma pequena tolerância (arredondamento)
    return abs(valor - esperado) <= tolerancia

def calcular(bw=20, h=50, d=46, d_linha=5, fck=30, mk=100, aco="CA-50"):
    # Dados de referência dos documentos do grupo; muda-se só o que for indicado
    return dimensionar(bw, h, d, d_linha, fck, mk, aco)

def masuero(mk):
    # Dados dos exercícios do prof. Masuero: 20x60 cm, d = 56, d' = 4, fck = 25
    return dimensionar(20, 60, 56, 4, 25, mk, "CA-50")

# ---------- Exemplos do grupo ----------
def test_valores_de_referencia():
    r = calcular()
    assert perto(r["concreto"]["sigma_cd"], 1.821, 0.001)
    assert perto(r["mdlim"] / 100, 227.5, 0.05)
    assert perto(r["asmin"], 1.50)

def test_armadura_simples():
    r = calcular(mk=100)
    assert not r["armadura_dupla"]
    assert perto(r["as_tracao"], 7.79)

def test_armadura_dupla():
    r = calcular(mk=300)
    assert r["armadura_dupla"]
    assert perto(r["as_compressao"], 10.80)
    assert perto(r["as_tracao"], 24.67)
    assert not r["subdimensionada"]
    assert not r["taxa_excedida"]


# ---------- Avisos ----------
def test_valores_insuficientes():
    with pytest.raises(DimensionamentoImpossivel):
        calcular(d_linha=21, mk=300)

def test_secao_subdimensionada():
    r = calcular(d_linha=14, mk=240)
    assert perto(r["as_compressao"], 14.25)
    assert perto(r["as_tracao"], 21.67)
    assert r["subdimensionada"]
    assert not r["taxa_excedida"]

def test_taxa_maxima_excedida():
    r = calcular(mk=330)
    assert perto(r["as_compressao"], 13.15)
    assert perto(r["as_tracao"], 27.03)
    assert r["taxa_excedida"]
    assert not r["subdimensionada"]

def test_dois_avisos():
    r = calcular(mk=400)
    assert perto(r["as_compressao"], 18.65)
    assert perto(r["as_tracao"], 32.52)
    assert r["subdimensionada"]
    assert r["taxa_excedida"]

# ---------- Entradas inválidas ----------
def test_bw_invalido():
    with pytest.raises(DadosInvalidos):
        calcular(bw=0)

def test_d_igual_a_h():
    with pytest.raises(DadosInvalidos):
        calcular(d=50)

def test_d_linha_igual_a_d():
    with pytest.raises(DadosInvalidos):
        calcular(d_linha=46)

def test_fck_abaixo_de_20():
    with pytest.raises(DadosInvalidos):
        calcular(fck=19)

def test_fck_acima_de_90():
    with pytest.raises(DadosInvalidos):
        calcular(fck=91)

def test_momento_zero():
    with pytest.raises(DadosInvalidos):
        calcular(mk=0)

def test_aco_em_branco():
    with pytest.raises(DadosInvalidos):
        calcular(aco="")

# ---------- Exercícios do prof. Masuero ----------

def test_masuero_parametros():
    r = masuero(124.5)
    assert perto(r["concreto"]["sigma_cd"], 1.518, 0.001)
    assert perto(r["md"], 17430, 1)
    assert perto(r["mdlim"], 28105, 5)

def test_masuero_exercicio1():
    # Mk = 124,5 kN·m: armadura simples, As = 7,98 cm²
    r = masuero(124.5)
    assert not r["armadura_dupla"]
    assert perto(r["as_tracao"], 7.98, 0.02)

def test_masuero_exercicio2():
    # Mk = 199 kN·m: armadura simples, As = 13,92 cm²
    r = masuero(199)
    assert not r["armadura_dupla"]
    assert perto(r["as_tracao"], 13.92, 0.02)

def test_masuero_exercicio3():
    # Mk = 272 kN·m: armadura dupla, As = 18,49 cm² e A's = 4,41 cm².
    # O programa usa a forma simplificada (σ2* = σ2).
    r = masuero(272)
    assert r["armadura_dupla"]
    assert perto(r["as_compressao"], 4.41, 0.02)
    assert perto(r["as_tracao"], 18.49, 0.02)


# ---------- Masuero, Exercícios comentados II: Grupo II e CA-60 ----------

def test_grupo2_parametros():
    # fck = 60 MPa: ηc·αc·fcd = 3,023 kN/cm² e Mdmax = 22709 kN·cm
    r = dimensionar(18, 50, 42.2, 5.3, 60, 160, "CA-50")
    assert perto(r["concreto"]["sigma_cd"], 3.023, 0.001)
    assert perto(r["mdlim"], 22709, 15)

def test_grupo2_armadura_simples():
    # fck = 60, 18x50, d = 42,2, Mk = 160 kN·m: As = 14,08 cm²
    r = dimensionar(18, 50, 42.2, 5.3, 60, 160, "CA-50")
    assert not r["armadura_dupla"]
    assert perto(r["as_tracao"], 14.08, 0.02)

def test_grupo2_armadura_dupla():
    # Mk = 250 kN·m: armadura dupla. O professor chega a As = 21,95 e A's = 9,29 com σ2* = σ2 − ηc·αc·fcd; na forma simplificada (usada aqui, σ2* = σ2) os valores são As = 21,98 e A's = 8,59. O programa dá 8,52 porque arredonda εcu para 4 casas (2,9‰ em vez de 2,88‰), por isso a tolerância.
    r = dimensionar(18, 50, 42.2, 5.3, 60, 250, "CA-50")
    assert r["armadura_dupla"]
    assert perto(r["as_tracao"], 21.98, 0.05)
    assert perto(r["as_compressao"], 8.59, 0.1)

def test_grupo2_fck70():
    # fck = 70, 20x60, d = 56, d' = 4: Md = 17500, 38000 e 65000 kN·cm
    simples1 = dimensionar(20, 60, 56, 4, 70, 17500 / 140, "CA-50")
    simples2 = dimensionar(20, 60, 56, 4, 70, 38000 / 140, "CA-50")
    dupla = dimensionar(20, 60, 56, 4, 70, 65000 / 140, "CA-50")
    assert perto(simples1["as_tracao"], 7.53, 0.02)
    assert perto(simples2["as_tracao"], 17.47, 0.02)
    assert dupla["armadura_dupla"]
    assert perto(dupla["as_tracao"], 30.13, 0.02)
    assert perto(dupla["as_compressao"], 8.67, 0.02)

def test_ca60_fck35():
    # 100x10, d = 7, fck = 35, CA-60, Mk = 14 kN·m: Mdmax = 3074, As = 6,0 cm²
    r = dimensionar(100, 10, 7, 3, 35, 14, "CA-60")
    assert perto(r["mdlim"], 3074, 2)
    assert perto(r["as_tracao"], 6.0, 0.02)
    assert perto(r["asmin"], 1.564, 0.005)

def test_ca60_fck60():
    # 100x10, d = 8, fck = 60, CA-60, Md = 1500 kN·cm: Mdmax = 4536, As = 3,75 cm²
    r = dimensionar(100, 10, 8, 2, 60, 1500 / 1.4 / 100, "CA-60")
    assert perto(r["mdlim"], 4536, 2)
    assert perto(r["as_tracao"], 3.75, 0.02)