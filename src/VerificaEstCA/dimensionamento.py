# dimensionamento à flexão de viga retangular de concreto armado

from math import sqrt

from materiais import ES, parametros_aco, parametros_concreto
from validacao import validar_dados

# erros que o dimensionamento pode gerar
class DadosInvalidos(Exception):
    pass

class DimensionamentoImpossivel(Exception):
    pass

def calcular_armadura(momento, bw, d, d_linha, concreto, aco):
    # armaduras (cm²) para um momento de cálculo em kN.cm
    # se momento <= mdlim é armadura simples, senão é dupla
    lambda_c = concreto["lambda_c"]
    sigma_cd = concreto["sigma_cd"]
    epsilon_cu = concreto["epsilon_cu"]
    fyd = aco["fyd"]

    xlim = concreto["xi_lim"] * d
    ylim = xlim * lambda_c
    mdlim = sigma_cd * bw * ylim * (d - ylim / 2)

    # armadura simples
    if momento <= mdlim:
        y = d - sqrt(d ** 2 - 2 * momento / (sigma_cd * bw))
        x = y / lambda_c
        as_tracao = sigma_cd * bw * (lambda_c * x) / fyd
        return as_tracao, 0.0, False

    # armadura dupla
    as1 = sigma_cd * bw * ylim / fyd
    delta_md = momento - mdlim
    epsilon_s2 = epsilon_cu * (xlim - d_linha) / xlim

    if d_linha >= xlim or epsilon_s2 <= 0:
        raise DimensionamentoImpossivel(
            "Valores insuficientes para o dimensionamento. Aumente h ou bw."
        )

    sigma_s2 = min(ES * epsilon_s2, fyd)
    braco = d - d_linha
    as_compressao = delta_md / (braco * sigma_s2)
    delta_as = delta_md / (braco * fyd)

    return as1 + delta_as, as_compressao, as_compressao > as1


def dimensionar(bw, h, d, d_linha, fck, mk, classe_aco):
    # dimensiona a viga e devolve um dicionário com os resultados 
    erros = validar_dados(bw, h, d, d_linha, fck, mk, classe_aco)
    if erros:
        raise DadosInvalidos(erros)

    concreto = parametros_concreto(fck)
    aco = parametros_aco(classe_aco)

    md = 1.4 * abs(mk) * 100

    # momento limite
    xlim = concreto["xi_lim"] * d
    ylim = xlim * concreto["lambda_c"]
    mdlim = concreto["sigma_cd"] * bw * ylim * (d - ylim / 2)

    # armadura para o momento atuante
    as_tracao, as_compressao, subdimensionada = calcular_armadura(
        md, bw, d, d_linha, concreto, aco
    )

    # armadura mínima
    wo = bw * h ** 2 / 6
    mdmin = 0.8 * wo * concreto["fctk_sup"]
    asmin_calc, as_compressao_min, min_subdimensionado = calcular_armadura(
        mdmin, bw, d, d_linha, concreto, aco
    )
    asmin = max(asmin_calc, 0.0015 * bw * h)

    # armaduras adotadas
    as_adotada = max(as_tracao, asmin)
    as_compressao_adotada = max(as_compressao, as_compressao_min)
    taxa_excedida = as_adotada + as_compressao_adotada > 0.04 * bw * h

    return {
        "concreto": concreto,
        "aco": aco,
        "md": md,
        "mdlim": mdlim,
        "armadura_dupla": md > mdlim,
        "as_tracao": as_tracao,
        "as_compressao": as_compressao,
        "subdimensionada": subdimensionada,
        "mdmin": mdmin,
        "minimo_exige_dupla": md <= mdlim < mdmin,
        "min_subdimensionado": min_subdimensionado,
        "asmin": asmin,
        "as_adotada": as_adotada,
        "as_compressao_adotada": as_compressao_adotada,
        "taxa_excedida": taxa_excedida,
    }