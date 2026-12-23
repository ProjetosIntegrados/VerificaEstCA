# validação dos dados de entrada

from math import isfinite

MSG_POSITIVO = "⚠️ Erro: Digite apenas números positivos!"
MSG_FCK = "⚠️ Erro: Digite um valor entre o intervalo de 20 e 90!"
MSG_MK = "⚠️ Erro: Digite um número e diferente de zero!"
MSG_D = "⚠️ Erro: A altura útil d deve ser menor que h."
MSG_D_LINHA = "⚠️ Erro: A distância d′ deve ser menor que d."
MSG_ACO = "⚠️ Erro: É preciso selecionar uma opção!"


def validar_dados(bw, h, d, d_linha, fck, mk, aco):
    # confere os dados da viga
    # devolve um dicionário (se estiver vazio, os dados estão corretos)
    erros = {}

    for nome, valor in (("bw", bw), ("h", h), ("d", d), ("d_linha", d_linha)):
        if not isfinite(valor) or valor <= 0:
            erros[nome] = MSG_POSITIVO

    if not isfinite(fck) or not 20 <= fck <= 90:
        erros["fck"] = MSG_FCK

    if not isfinite(mk) or mk == 0:
        erros["mk"] = MSG_MK

    if aco not in ("CA-50", "CA-60"):
        erros["aco"] = MSG_ACO

    # d deve ser menor que h, e d' menor que d
    if "h" not in erros and "d" not in erros and d >= h:
        erros["d"] = MSG_D
    if "d" not in erros and "d_linha" not in erros and d_linha >= d:
        erros["d_linha"] = MSG_D_LINHA

    return erros