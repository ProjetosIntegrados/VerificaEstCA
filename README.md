# VerificaEstCA

**Programa computacional para dimensionamento da armadura longitudinal de vigas de concreto armado de seção retangular, com interface gráfica.**

> [!WARNING]
> Este projeto foi desenvolvido por estudantes no contexto de uma disciplina de graduação e tem finalidade exclusivamente educacional. Os resultados não foram validados para uso profissional e devem ser verificados de forma independente.

## Descrição

O dimensionamento de vigas de concreto armado envolve cálculos repetitivos (parâmetros do concreto, momento-limite, áreas de aço, limites de armadura) e a repetição manual dessas etapas consome tempo e favorece erros. O **VerificaEstCA** automatiza o cálculo da armadura longitudinal de uma viga de seção retangular submetida à flexão simples, mostrando ao usuário os parâmetros intermediários e os resultados, para que possa servir de apoio didático a estudantes e professores de Engenharia Civil.

### O que o programa faz

- Recebe os dados da seção (bw, h, d, d′, c), a resistência do concreto (fck), o momento característico (Mk) e a classe do aço (CA-50 ou CA-60).
- Valida as entradas e indica o erro junto a cada campo.
- Determina os parâmetros do concreto conforme o fck (concretos dos Grupos I e II da NBR 6118, com fck de 20 a 90 MPa): ηc, αc, λ, εcu, ξlim, fct,m, fctk,sup, fcd e σcd.
- Calcula o momento de cálculo (Md = 1,4·Mk) e o momento-limite (Md,lim) e identifica se o caso é de **armadura simples** ou **armadura dupla**.
- Calcula as áreas de armadura de tração (As) e de compressão (As′).
- Verifica os limites normativos: armadura mínima (As,min) e taxa máxima de armadura (4% de bw·h).
- Apresenta os resultados em tela e permite voltar e recalcular com novos dados.

### Escopo e limitações

- Apenas **flexão simples** em **seção retangular**; não faz verificação ao cisalhamento, estados-limites de serviço (fissuração e flecha), detalhamento nem escolha de bitolas.
- O momento é informado como valor característico, e o coeficiente de majoração é fixo (γf = 1,4), assim como γc = 1,4 e os valores de fyd (CA-50: 43,48 kN/cm²; CA-60: 52,17 kN/cm²).
- O programa não gera relatório de cálculo; os resultados são exibidos apenas na interface.
- Não há pré-dimensionamento: o usuário informa a geometria da seção.

## Requisitos

- Python 3.11, 3.12 ou 3.13
- Tkinter (já incluído na instalação padrão do Python no Windows e no macOS; no Linux, instale o pacote `python3-tk`)
- [Poetry](https://python-poetry.org/) (opcional, usado para gerenciar o ambiente e as dependências de desenvolvimento)

O programa usa apenas a biblioteca padrão do Python.

## Instalação

```bash
git clone https://github.com/ProjetosIntegrados/VerificaEstCA.git
cd VerificaEstCA
poetry install
```

## Como executar

```bash
poetry run python src/VerificaEstCA/main.py
```

Ou, sem o Poetry:

```bash
python src/VerificaEstCA/main.py
```

## Como usar

1. **Tela inicial:** preencha todos os campos e selecione a classe do aço.

   | Campo | Descrição | Unidade |
   |---|---|---|
   | bw | Largura da seção | cm |
   | h | Altura da seção | cm |
   | d | Altura útil (d < h) | cm |
   | d′ | Distância da fibra comprimida ao CG da armadura de compressão (d′ < d) | cm |
   | c | Cobrimento | cm |
   | fck | Resistência característica do concreto (20 a 90) | MPa |
   | Mk | Momento característico (diferente de zero) | kN·m |
   | Aço | CA-50 ou CA-60 | — |

2. **Tela de parâmetros:** o programa mostra os dados informados e os parâmetros do concreto calculados a partir do fck. Use **Voltar** para corrigir os dados ou **Próximo** para continuar.
3. **Tela de resultados:** são exibidos Md, Md,lim, o caso (armadura simples ou dupla), As, As′, As,min e o valor de armadura adotado, com avisos quando a seção é subdimensionada ou a taxa máxima é excedida. **Finalizar** retorna à tela inicial.

## Exemplos

Os valores abaixo foram obtidos com as mesmas fórmulas do programa.

**Exemplo 1: armadura simples**

| Entrada | Valor |
|---|---|
| bw / h / d / d′ / c | 20 / 50 / 45 / 4 / 3 cm |
| fck | 30 MPa |
| Mk | 100 kN·m |
| Aço | CA-50 |

Resultado: Md = 140,00 kN·m, Md,lim = 217,76 kN·m (armadura simples), As = 8,01 cm², As′ = 0,00 cm², As,min = 1,50 cm². Armadura adotada: **8,01 cm²**.

**Exemplo 2: armadura dupla**

Mesma seção e materiais do Exemplo 1, com Mk = 200 kN·m.

Resultado: Md = 280,00 kN·m, Md,lim = 217,76 kN·m (armadura dupla), As = 17,06 cm², As′ = 3,49 cm². Armadura adotada: **17,06 cm²**.

<!-- PREENCHER: adicionar prints das telas e arquivos de exemplo em exemplos/ e linká-los aqui. -->

## Testes

<!-- PREENCHER: quando houver testes em tests/, descrever aqui o que eles cobrem. -->

Para executar os testes automatizados:

```bash
poetry run pytest
```

## Estrutura do projeto

```text
.
├── src/
│   └── VerificaEstCA/
│       ├── __init__.py
│       └── main.py        # interface gráfica e cálculos
├── tests/                 # testes automatizados
├── exemplos/              # exemplos de uso
├── docs/                  # documentação
├── pyproject.toml
├── LICENSE
└── README.md
```

## Desenvolvimento

Para contribuir: faça um fork, crie uma branch para a alteração, faça commits descritivos e abra um pull request para o repositório original. Problemas e sugestões podem ser registrados em *Issues*.

## Autores

**Alunos**

- Caio Vinicius Guimarães de Lima
- Isadora Daniel dos Santos
- João Vitor Ballardin

**Professores orientadores**

- Felipe Pinto da Motta Quevedo
- Felipe Schaedler de Almeida

## Referências

1. ASSOCIAÇÃO BRASILEIRA DE NORMAS TÉCNICAS. **ABNT NBR 6118:2023** — Projeto de estruturas de concreto — Procedimento. Rio de Janeiro: ABNT, 2023.
2. MANICA, Paula. Slides da disciplina de Estruturas de Concreto Armado II. UFRGS.
3. MASUERO, João Ricardo. Material da disciplina de Estruturas de Concreto Armado I. UFRGS.
4. Material didático sobre dimensionamento à flexão de elementos de concreto armado, Grupos I e II de concretos, com base na ABNT NBR 6118:2023.

## Licença

Distribuído sob a licença MIT. Consulte o arquivo [`LICENSE`](LICENSE).