# interface gráfica

import tkinter as tela
from tkinter import ttk
from tkinter import font as fonte

from dimensionamento import DimensionamentoImpossivel, dimensionar
from materiais import parametros_aco, parametros_concreto
from validacao import MSG_ACO, MSG_FCK, MSG_MK, MSG_POSITIVO, validar_dados

TAMANHO_FONTE = 12  

CAMPOS = [
    ("bw", "Largura da Seção - bw (cm):", MSG_POSITIVO),
    ("h", "Altura da Seção - h (cm):", MSG_POSITIVO),
    ("d", "Altura útil - d (cm):", MSG_POSITIVO),
    ("d_linha", "Distância da fibra comprimida ao CG - d' (cm):", MSG_POSITIVO),
    ("fck", "Resistência Característica do Concreto - fck (MPa):", MSG_FCK),
    ("mk", "Momento Característico - Mk (kN*m):", MSG_MK),
]
ROTULO_ACO = "Resistência de Escoamento do Aço - fyk (MPa):"

class Aplicativo:
    def __init__(self):
        self.janela = tela.Tk()
        self.janela.title(
            "INTERFACE PARA DIMENSIONAMENTO DAS ARMADURAS DE VIGAS DE CONCRETO ARMADO"
        )
        
        for nome in ("TkDefaultFont", "TkTextFont", "TkFixedFont"):
            fonte.nametofont(nome).configure(size=TAMANHO_FONTE)

        self.entradas = {}   # caixas de digitação
        self.avisos = {}     # textos de aviso
        self.dados = {}      # dados validados
        self.tela_inicial()

    def executar(self):
        self.janela.mainloop()

    def limpar_tela(self):
        for componente in self.janela.winfo_children():
            componente.destroy()

    def exibir(self, texto, **opcoes):
        tela.Label(self.janela, text=texto, **opcoes).pack(anchor="w", padx=15)

    # tela 1: entrada de dados
    def tela_inicial(self):
        self.limpar_tela()
        self.entradas.clear()
        self.avisos.clear()
        self.dados.clear()

        for nome, texto, _ in CAMPOS:
            tela.Label(self.janela, text=texto).pack()
            caixa = tela.Entry(self.janela)
            caixa.pack()
            self.entradas[nome] = caixa
            aviso = tela.Label(self.janela, text="", fg="red",
                               font=("Arial", TAMANHO_FONTE - 2))
            aviso.pack()
            self.avisos[nome] = aviso

        tela.Label(self.janela, text=ROTULO_ACO).pack()
        self.opcao_aco = ttk.Combobox(
            self.janela, values=["CA-50", "CA-60"], state="readonly"
        )
        self.opcao_aco.pack()
        self.aviso_aco = tela.Label(self.janela, text="", fg="red",
                                    font=("Arial", TAMANHO_FONTE - 2))
        self.aviso_aco.pack()

        self.botao_avancar = tela.Button(
            self.janela, text="Ok", bg="green", fg="white",
            font=("Arial", TAMANHO_FONTE + 2, "bold"), command=self.clicar_ok,
        )
        self.botao_avancar.pack(pady=15)

        self.mensagem_validacao = tela.Label(self.janela, text="", fg="green")
        self.mensagem_validacao.pack()

    def clicar_ok(self):
        # valida e avança se o preechimento estiver correto
        valores = {}
        erros_formato = False

        for nome, _, mensagem in CAMPOS:
            self.avisos[nome].config(text="")
            try:
                valores[nome] = float(self.entradas[nome].get())
            except ValueError:
                self.avisos[nome].config(text=mensagem)
                erros_formato = True

        classe_aco = self.opcao_aco.get()
        self.aviso_aco.config(text="")
        if not classe_aco:
            self.aviso_aco.config(text=MSG_ACO)
            return
        if erros_formato:
            return

        # confere as regras
        erros = validar_dados(
            valores["bw"], valores["h"], valores["d"], valores["d_linha"],
            valores["fck"], valores["mk"], classe_aco,
        )
        if erros:
            for nome, mensagem in erros.items():
                if nome in self.avisos:
                    self.avisos[nome].config(text=mensagem)
            return

        self.dados = dict(valores, classe_aco=classe_aco)
        self.mensagem_validacao.config(text="Dados da viga validados")
        self.botao_avancar.config(state="disabled")
        self.janela.after(3000, self.tela_parametros)

    # tela 2: parâmetros dos materiais
    def tela_parametros(self):
        dados = self.dados
        concreto = parametros_concreto(dados["fck"])
        aco = parametros_aco(dados["classe_aco"])

        self.limpar_tela()

        rodape = tela.Frame(self.janela)
        rodape.pack(side="bottom", fill="x", padx=15, pady=12)
        tela.Button(rodape, text="Voltar", command=self.tela_inicial).pack(side="left")
        tela.Button(rodape, text="Próximo", command=self.tela_final).pack(side="right")

        # Dados informados
        for nome, texto, _ in CAMPOS:
            self.exibir(f"{texto} {dados[nome]}")
        self.exibir(f"{ROTULO_ACO} {dados['classe_aco']}")

        tela.Label(
            self.janela,
            text="A partir do fck informado, foram determinados os parâmetros do concreto:",
            justify="left", wraplength=560,
        ).pack(anchor="w", padx=15, pady=(12, 6))

        parametros = [
            f"ηc: {concreto['eta_c']:.3f}",
            f"αc: {concreto['alfa_c']:.3f}",
            f"λ: {concreto['lambda_c']:.3f}",
            f"εcu: {concreto['epsilon_cu']:.4f}",
            f"ξlim: {concreto['xi_lim']:.2f}",
            f"fct,m: {concreto['fct_m']:.3f} kN/cm²",
            f"fctk,sup: {concreto['fctk_sup']:.5f} kN/cm²",
            f"fcd: {concreto['fcd']:.4f} kN/cm²",
            f"fyd: {aco['fyd']:.2f} kN/cm²",
            f"σcd: {concreto['sigma_cd']:.4f} kN/cm²",
            f"εyd: {aco['epsilon_yd']:.6f}",
        ]
        for texto in parametros:
            self.exibir(texto)

    # tela 3: resultados
    def tela_final(self):
        self.limpar_tela()
        dados = self.dados

        try:
            r = dimensionar(
                dados["bw"], dados["h"], dados["d"], dados["d_linha"],
                dados["fck"], dados["mk"], dados["classe_aco"],
            )
        except DimensionamentoImpossivel as e:
            self.exibir(str(e), fg="red")
            self.janela.after(5000, self.tela_inicial)
            return

        negrito = ("Arial", TAMANHO_FONTE, "bold")
        self.exibir("Momento de Cálculo e Momento-Limite:", font=negrito)
        self.exibir(f"Md: {r['md'] / 100:.2f} kN·m")
        self.exibir(f"Mdlim: {r['mdlim'] / 100:.2f} kN·m")
        caso = "Caso de Armadura Dupla" if r["armadura_dupla"] else "Caso de Armadura Simples"
        self.exibir(caso, font=negrito, fg="blue")

        self.exibir("Valores de Armadura:", font=negrito)
        self.exibir(f"As: {r['as_tracao']:.2f} cm²")
        self.exibir(f"As′: {r['as_compressao']:.2f} cm²")
        if r["subdimensionada"]:
            self.exibir("A seção está subdimensionada")

        self.exibir(f"Asmin: {r['asmin']:.2f} cm²")
        if r["minimo_exige_dupla"]:
            self.exibir("O momento mínimo exige armadura dupla.")
        if r["subdimensionada"] or r["min_subdimensionado"]:
            self.exibir("A seção está subdimensionada")

        self.exibir(
            f"Armadura de compressão adotada (As′): {r['as_compressao_adotada']:.2f} cm²"
        )
        resultado = f"Valor de Armadura adotado: {r['as_adotada']:.2f} cm²"
        if r["taxa_excedida"]:
            self.exibir(resultado + " — taxa máxima excedida", fg="red")
        else:
            self.exibir(resultado)

        tela.Button(self.janela, text="Finalizar",
                    command=self.tela_inicial).pack(pady=15)

def iniciar():
    Aplicativo().executar()

if __name__ == "__main__":
    iniciar()