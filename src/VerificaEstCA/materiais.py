# propriedades do concreto e do aço

from math import log

# módulo de elasticidade do aço 
ES = 21000

# fyd de cada classe de aço
FYD_POR_CLASSE = {"CA-50": 43.48, "CA-60": 52.17}

def parametros_concreto(fck):
    # calcula os parâmetros do concreto a partir do fck (MPa)
    if fck <= 40:
        eta_c = 1.0
    else:
        eta_c = round((40 / fck) ** (1 / 3), 3)

    if fck <= 50:
        alfa_c = 0.85
        lambda_c = 0.8
        epsilon_cu = 0.0035
        xi_lim = 0.45
        fct_m = round(0.03 * fck ** (2 / 3), 3)
    else:
        alfa_c = round(0.85 * (1 - (fck - 50) / 200), 3)
        lambda_c = round(0.8 - (fck - 50) / 400, 3)
        epsilon_cu = round(0.0026 + 0.035 * ((90 - fck) / 100) ** 4, 4)
        xi_lim = 0.35
        fct_m = round(0.212 * log(1 + 0.11 * fck), 3)

    fctk_sup = fct_m * 1.3
    fcd = fck / 14  
    sigma_cd = alfa_c * eta_c * fcd

    return {
        "eta_c": eta_c,
        "alfa_c": alfa_c,
        "lambda_c": lambda_c,
        "epsilon_cu": epsilon_cu,
        "xi_lim": xi_lim,
        "fct_m": fct_m,
        "fctk_sup": fctk_sup,
        "fcd": fcd,
        "sigma_cd": sigma_cd,
    }

def parametros_aco(classe):
    # devolve fyd e epsilon_yd para a classe do aço
    fyd = FYD_POR_CLASSE[classe]
    return {"fyd": fyd, "epsilon_yd": fyd / ES}