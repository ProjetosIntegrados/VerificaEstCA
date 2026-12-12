# solicita os dados e mostra os resultados

from dimensionamento import (
    DadosInvalidos,
    DimensionamentoImpossivel,
    dimensionar,
)

def pedir_numero(texto):
    # solicita um número até digitar um valor válido
    while True:
        try:
            return float(input(texto).replace(",", "."))
        except ValueError:
            print("Digite um número.")

def mostrar_resultados(r):
    
    c = r["concreto"]
    print("\nParâmetros:")
    print(f"  ηc = {c['eta_c']:.3f}   αc = {c['alfa_c']:.3f}   λ = {c['lambda_c']:.3f}")
    print(f"  εcu = {c['epsilon_cu']:.4f}   ξlim = {c['xi_lim']:.2f}")
    print(f"  fcd = {c['fcd']:.4f} kN/cm²   σcd = {c['sigma_cd']:.4f} kN/cm²")
    print(f"  fyd = {r['aco']['fyd']:.2f} kN/cm²")

    print("\nMomentos:")
    print(f"  Md    = {r['md'] / 100:.2f} kN·m")
    print(f"  Mdlim = {r['mdlim'] / 100:.2f} kN·m")
    print("  Armadura dupla" if r["armadura_dupla"] else "  Armadura simples")

    print("\nArmaduras:")
    print(f"  As    = {r['as_tracao']:.2f} cm²")
    print(f"  As′   = {r['as_compressao']:.2f} cm²")
    print(f"  Asmin = {r['asmin']:.2f} cm²")
    if r["minimo_exige_dupla"]:
        print("  O momento mínimo exige armadura dupla.")
    if r["subdimensionada"] or r["min_subdimensionado"]:
        print("  A seção está subdimensionada")

    print("\nAdotado:")
    print(f"  As  = {r['as_adotada']:.2f} cm²")
    print(f"  As′ = {r['as_compressao_adotada']:.2f} cm²")
    if r["taxa_excedida"]:
        print("  Taxa máxima excedida")

def executar():
    print("DIMENSIONAMENTO DE VIGAS DE CONCRETO ARMADO\n")
    while True:
        bw = pedir_numero("Largura da seção - bw (cm): ")
        h = pedir_numero("Altura da seção - h (cm): ")
        d = pedir_numero("Altura útil - d (cm): ")
        d_linha = pedir_numero("Distância da fibra comprimida ao CG - d' (cm): ")
        fck = pedir_numero("fck (MPa): ")
        mk = pedir_numero("Momento característico - Mk (kN·m): ")
        aco = input("Aço (CA-50 ou CA-60): ").strip().upper()

        try:
            resultado = dimensionar(bw, h, d, d_linha, fck, mk, aco)
        except DadosInvalidos as erro:
            print()
            for mensagem in erro.args[0].values():
                print(mensagem)
            print("Digite os dados novamente.\n")
        except DimensionamentoImpossivel as erro:
            print(f"\n{erro}\nDigite os dados novamente.\n")
        else:
            mostrar_resultados(resultado)
            return

if __name__ == "__main__":
    executar()