# VerificaEstCA

Programa para dimensionar as armaduras longitudinais de vigas retangulares de concreto armado à flexão simples, segundo a ABNT NBR 6118.

> [!WARNING]
> Este projeto foi desenvolvido por estudantes em uma disciplina de graduação e tem finalidade educacional. Os resultados foram comparados com exercícios resolvidos (veja [Testes](#testes)), mas não foram validados para uso profissional. Verifique-os de forma independente.

## Descrição

Dimensionar uma viga à flexão exige cálculos repetitivos: parâmetros do concreto, momento-limite, armaduras e verificações de limites. O VerificaEstCA automatiza essas etapas para estudantes e professores de Engenharia Civil.

O programa recebe a geometria da seção, a resistência do concreto, a classe do aço e o momento característico. Ele devolve:

- se o caso é de armadura simples ou dupla;
- a área de armadura tracionada (As) e comprimida (A′s);
- a armadura mínima e a verificação da taxa máxima;
- avisos de seção subdimensionada, taxa máxima excedida ou dimensões insuficientes.

### Escopo

- Seção retangular, flexão simples (esforço normal nulo), Estado-Limite Último.
- Concretos de C20 a C90 (Grupos I e II) e aços CA-50 e CA-60.
- Uma camada de armadura tracionada e uma de armadura comprimida.

Não fazem parte: cisalhamento, estados-limite de serviço (fissuração e flecha), seções T, ancoragem, detalhamento das armaduras, verificação da capacidade resistente de uma seção já armada e redistribuição de momentos.

## Estrutura do projeto

```text
.
├── src/VerificaEstCA/
│   ├── materiais.py         # parâmetros do concreto e do aço
│   ├── validacao.py         # conferência dos dados de entrada
│   ├── dimensionamento.py   # cálculo das armaduras (sem interface)
│   ├── terminal.py          # uso pelo terminal
│   └── interface.py         # interface gráfica (tkinter)
├── tests/                   # testes automáticos (pytest)
├── exemplos/                # exemplos de uso com resultados esperados
├── docs/                    # memorial de cálculo e figuras
├── pyproject.toml
├── LICENSE
└── README.md
```

O cálculo (`dimensionamento.py`) não depende da interface. Por isso ele pode ser usado e testado sozinho.

## Instalação

São necessários o Python 3.11 ou mais recente e o tkinter, que já vem com o Python no Windows. O programa não usa bibliotecas externas.

1. Baixe o repositório (botão **Code > Download ZIP** no GitHub) e extraia a pasta, ou use `git clone`.
2. Não é preciso instalar mais nada para executar o programa.

Para rodar os testes, é necessário também o pytest (veja [Testes](#testes)).

## Execução

Há duas formas de usar o programa.

**Pelo terminal.** Execute o arquivo `src/VerificaEstCA/terminal.py`:

```bash
python src/VerificaEstCA/terminal.py
```

No Windows, se o comando `python` não funcionar, use `py` no lugar. No VS Code, também dá para abrir o arquivo e clicar no botão de executar.

**Pela interface gráfica.** Execute o arquivo `src/VerificaEstCA/interface.py`:

```bash
python src/VerificaEstCA/interface.py
```

Nas duas formas, informe:

| Dado | Símbolo | Unidade |
| --- | --- | --- |
| Largura da seção | bw | cm |
| Altura da seção | h | cm |
| Altura útil | d | cm |
| Distância da fibra comprimida ao centro da armadura comprimida | d′ | cm |
| Resistência característica do concreto (20 a 90) | fck | MPa |
| Momento característico (diferente de zero) | Mk | kN·m |
| Classe do aço | CA-50 ou CA-60 | |

Os dados devem satisfazer 0 < d′ < d < h. Se algum dado for inválido, o programa mostra a mensagem e pede de novo.

## Exemplo de uso

Viga de 20 x 50 cm, d = 46 cm, d′ = 5 cm, fck = 30 MPa, aço CA-50 e Mk = 300 kN·m. A sessão no terminal é esta (os valores à direita dos dois pontos são digitados pelo usuário):

```text
DIMENSIONAMENTO DE VIGAS DE CONCRETO ARMADO

Largura da seção - bw (cm): 20
Altura da seção - h (cm): 50
Altura útil - d (cm): 46
Distância da fibra comprimida ao CG - d' (cm): 5
fck (MPa): 30
Momento característico - Mk (kN·m): 300
Aço (CA-50 ou CA-60): CA-50

Parâmetros:
  ηc = 1.000   αc = 0.850   λ = 0.800
  εcu = 0.0035   ξlim = 0.45
  fcd = 2.1429 kN/cm²   σcd = 1.8214 kN/cm²
  fyd = 43.48 kN/cm²

Momentos:
  Md    = 420.00 kN·m
  Mdlim = 227.55 kN·m
  Armadura dupla

Armaduras:
  As    = 24.67 cm²
  As′   = 10.80 cm²
  Asmin = 1.50 cm²

Adotado:
  As  = 24.67 cm²
  As′ = 10.80 cm²
```

Como Md = 1,4 · 300 = 420 kN·m é maior que o momento-limite (227,55 kN·m), a viga precisa de armadura dupla.

Com Mk = 100 kN·m e os mesmos dados, Md = 140 kN·m fica abaixo do momento-limite. O resultado é armadura simples, com As = 7,79 cm² e A′s = 0.

O cálculo também pode ser chamado em um programa Python, sem interface. Salve este código na pasta `src/VerificaEstCA` e execute:

```python
from dimensionamento import dimensionar

r = dimensionar(bw=20, h=50, d=46, d_linha=5, fck=30, mk=300, classe_aco="CA-50")
print(f"As  = {r['as_tracao']:.2f} cm²")
print(f"As' = {r['as_compressao']:.2f} cm²")
```

A função devolve um dicionário com todos os resultados (`md`, `mdlim`, `armadura_dupla`, `as_tracao`, `as_compressao`, `asmin`, `as_adotada`, `as_compressao_adotada`, `subdimensionada`, `taxa_excedida` e outros). Com dados inválidos, levanta `DadosInvalidos`. Quando a seção não comporta armadura dupla, levanta `DimensionamentoImpossivel`.

Mais exemplos, com os resultados esperados e capturas de tela, estão em [`exemplos/`](exemplos/).

## Fundamentação teórica

O dimensionamento segue a ABNT NBR 6118:2023, com o diagrama retangular simplificado de tensões no concreto (item 17.2.2). A formulação completa está no [memorial de cálculo](docs/). Os itens da norma citados abaixo devem ser conferidos na edição vigente.

![Seção transversal, diagrama de deformações e diagrama de tensões](docs/figuras/secao_deformacoes_tensoes.png)

### Hipóteses

- Seções planas permanecem planas e há aderência perfeita entre o aço e o concreto.
- O concreto não resiste à tração. Na compressão, a tensão é uniforme (σcd) em uma altura y = λ·x.
- O aço tem diagrama elástico-perfeitamente plástico, com Es = 21 000 kN/cm².
- Coeficientes: γc = 1,4, γs = 1,15 e γf = 1,4 (combinação normal).
- Unidades: kN e cm. O fck é informado em MPa e o momento em kN·m.

### Parâmetros dos materiais

Com fck em MPa. O concreto é do Grupo I para fck ≤ 50 e do Grupo II para 50 < fck ≤ 90.

| Parâmetro | Grupo I | Grupo II |
| --- | --- | --- |
| ηc (item 8.2.10.1) | 1,0 se fck ≤ 40; (40/fck)^(1/3) se fck > 40 | (40/fck)^(1/3) |
| αc | 0,85 | 0,85·[1 − (fck − 50)/200] |
| λ | 0,80 | 0,80 − (fck − 50)/400 |
| εcu | 0,0035 | 0,0026 + 0,035·[(90 − fck)/100]^4 |
| ξlim = (x/d)lim (item 14.6.4.3) | 0,45 | 0,35 |
| fct,m (MPa) | 0,3·fck^(2/3) | 2,12·ln(1 + 0,11·fck) |

$$f_{cd} = \frac{f_{ck}}{\gamma_c}, \qquad \sigma_{cd} = \alpha_c \, \eta_c \, f_{cd}, \qquad f_{ctk,sup} = 1{,}3 \, f_{ct,m}, \qquad f_{yd} = \frac{f_{yk}}{\gamma_s}$$

### Momento-limite

$$M_d = \gamma_f \, M_k, \qquad x_{lim} = \xi_{lim} \, d, \qquad y_{lim} = \lambda \, x_{lim}$$

$$M_{d,lim} = \sigma_{cd} \, b_w \, y_{lim} \left( d - \frac{y_{lim}}{2} \right)$$

Se Md ≤ Md,lim, a armadura é simples. Caso contrário, é dupla.

### Armadura simples

$$y = d - \sqrt{d^2 - \frac{2 M_d}{\sigma_{cd} \, b_w}}, \qquad A_s = \frac{\sigma_{cd} \, b_w \, y}{f_{yd}}, \qquad A'_s = 0$$

### Armadura dupla

A linha neutra é fixada em xlim. O concreto, com a armadura As1, resiste a Md,lim. O excesso ΔMd é resistido por um binário entre A′s e uma armadura tracionada adicional ΔAs, com braço d − d′.

$$A_{s1} = \frac{\sigma_{cd} \, b_w \, y_{lim}}{f_{yd}}, \qquad \Delta M_d = M_d - M_{d,lim}$$

$$\varepsilon_{s2} = \varepsilon_{cu} \, \frac{x_{lim} - d'}{x_{lim}}, \qquad \sigma_{s2} = \min(E_s \, \varepsilon_{s2} \, ; \, f_{yd})$$

$$A'_s = \frac{\Delta M_d}{(d - d') \, \sigma_{s2}}, \qquad \Delta A_s = \frac{\Delta M_d}{(d - d') \, f_{yd}}, \qquad A_s = A_{s1} + \Delta A_s$$

O programa não desconta σcd da tensão na armadura comprimida (σ2* = σ2). É a forma simplificada apresentada por Masuero (2020a, 2020b). A forma completa dá um A′s um pouco maior, com a mesma armadura tracionada total.

Se d′ ≥ xlim, a armadura comprimida fica na região tracionada e o programa pede aumento de h ou de bw. Se A′s > As1, a seção é indicada como subdimensionada.

### Armadura mínima e taxa máxima

A armadura mínima (item 17.3.5.2.1) é a que resulta do momento mínimo, com piso de 0,15 % da área da seção. A taxa máxima (item 17.3.5.2.4) é de 4 %.

$$W_0 = \frac{b_w \, h^2}{6}, \qquad M_{d,min} = 0{,}8 \, W_0 \, f_{ctk,sup}, \qquad A_{s,min} = \max\left( A_s(M_{d,min}) \, ; \, 0{,}0015 \, b_w \, h \right)$$

$$A_{s,adotada} + A'_s \le 0{,}04 \, b_w \, h$$

## Testes

Os testes ficam em [`tests/`](tests/) e não usam a interface gráfica. Eles chamam a função `dimensionar` e comparam o resultado com valores esperados. São 24 testes:

- exercícios resolvidos de Masuero (2020), com armadura simples e dupla, comparados com a resolução manuscrita do professor: os exercícios 1, 2 e 3 de Masuero (2020a), com concreto do Grupo I (fck = 25 MPa), e os exercícios de Masuero (2020b), com concreto do Grupo II (fck = 60 e 70 MPa) e aço CA-60. Cópias dos dois materiais estão na pasta [`docs/`](docs/);
- exemplos e casos de verificação do grupo (armadura simples e dupla, valores insuficientes, seção subdimensionada, taxa máxima excedida e os dois avisos juntos);
- entradas inválidas (bw nulo, d = h, d′ = d, fck fora de 20 a 90 MPa, Mk nulo e aço em branco).

Para executar, crie um ambiente virtual, instale o pytest e rode, na raiz do projeto:

```bash
python -m venv .venv
.venv\Scripts\python.exe -m pip install pytest
.venv\Scripts\python.exe -m pytest
```

No Linux e no macOS, use `.venv/bin/python` no lugar de `.venv\Scripts\python.exe`. O resultado esperado é `24 passed`.

Os valores esperados dos casos do grupo foram obtidos com o próprio programa e servem para detectar mudanças indevidas. A validação independente é a comparação com os exercícios de Masuero (2020a, 2020b). Nos exemplos do Grupo II, o programa arredonda a deformação εcu para 4 casas decimais (2,9‰ em vez de 2,88‰ para fck = 60 MPa), o que muda A′s em cerca de 1%. A resistência média à tração fct,m do Grupo II usa 2,12·ln(1 + 0,11·fck); o professor indica 2,12·ln(1 + 0,11·(fck + 8)) para a NBR 6118:2023, o que altera a armadura mínima nesses concretos (ainda sem teste de referência).

## Autores

**Alunos**

* Caio Vinicius Guimarães de Lima (8º semestre)
* Isadora Daniel dos Santos (9º semestre)
* João Vitor Ballardin (9º semestre)

**Professores orientadores**

* Felipe Pinto da Motta Quevedo
* Felipe Schaedler de Almeida

## Referências

1. ASSOCIAÇÃO BRASILEIRA DE NORMAS TÉCNICAS. **ABNT NBR 6118:2023**: Projeto de estruturas de concreto: Procedimento. Rio de Janeiro: ABNT, 2023.
2. MASUERO, J. R. **Flexão de seção retangular: dimensionamento, exercícios comentados I**. Material didático manuscrito, 5 ago. 2020 (2020a).
3. MASUERO, J. R. **Flexão de seção retangular: dimensionamento, exercícios comentados II**. Material didático manuscrito, 4 ago. 2020 (2020b).
4. Material didático da disciplina de Estruturas de Concreto Armado II, profa. Paula Manica.
5. Material didático sobre dimensionamento à flexão de elementos de concreto armado, Grupos I e II de concretos, com base na NBR 6118:2023.

## Licença

Este projeto está distribuído sob a licença MIT. Consulte o arquivo [`LICENSE`](LICENSE).
