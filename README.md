# SSVEP e ritmo beta como indicadores de atenção em BCI

Trabalho da disciplina OPT098 (Tópicos Especiais em Sistemas de Computação), ministrada pelo Prof. Dr. Rodrigo Hübner na UTFPR Campo Mourão.

Autores: Kalil Nege, Pedro Borges de Araujo e Marlus Zabla Lipsuk.

## Sobre o projeto

O projeto analisa sinais de EEG da base [BETA](http://bci.med.tsinghua.edu.cn/download.html) ([Liu et al., 2020](https://doi.org/10.3389/fnins.2020.00627)), que conta com gravações de 70 participantes em 64 canais usando um teclado virtual de 40 teclas (frequências de 8 a 15,8 Hz, com passo de 0,2 Hz).

Quando uma tecla pisca a uma frequência como 12 Hz, a resposta SSVEP gera picos no espectro em 12 Hz e também em harmônicos como 24 Hz, que cai dentro da banda beta (13–30 Hz). Por isso, os notebooks separam a janela da dica visual (0,5 s antes da luz) e a janela dos primeiros 2 s com estímulo, comparando os ritmos frontais e centrais (beta e razão teta/beta) com a resposta SSVEP nos canais posteriores, além de avaliar a classificação das 40 teclas.

## Notebooks

| Etapa | O que abrir | O que observar |
|---|---|---|
| 01 · Carregamento | [Organização da BETA](beta/01_carregamento_dados.ipynb) | Ordem das teclas, canais, blocos e duração dos ensaios. |
| 02 · Pré-processamento | [Filtragem e recorte](beta/02_pre_processamento.ipynb) | EEG antes e depois do filtro, dica de 0,5 s e janela de 2 s com luz. |
| 03 · Visualização | [EEG por estímulo](beta/03_visualizacao.ipynb) | Média dos quatro blocos em Oz e espectro para três teclas de S1. |
| 04 · Características | [Extração e montagem do vetor](beta/04_features.ipynb) | CCA e SNR por frequência, ritmos frontais e uma linha de 80 medidas por ensaio. |
| 05 · Visualização e seleção | [Distribuições e escolha das colunas](beta/05_visualizacao_selecao.ipynb) | ECDF, ROC AUC, comparação entre seletores e análise descritiva do ritmo beta. |
| 06 · Classificação | [Normalização e teste em pessoas novas](beta/06_classificacao_final.ipynb) | SVM, LDA, voto CCA e matriz de confusão nas 21 pessoas reservadas. |

## O que encontramos

No caderno 05 calculamos, para cada participante, a correlação de Spearman entre os ritmos e a relação sinal-ruído de banda estreita do SSVEP no mesmo ensaio. A tabela mostra a mediana das 70 correlações. Essa análise descritiva é independente da seleção do vetor para reconhecer teclas.

| Momento da medida dos ritmos | Beta relativo | Razão teta/beta |
|---|---:|---:|
| Durante a dica | +0,010 | +0,011 |
| Durante a luz | +0,036 | −0,042 |

Antes da luz, as duas associações ficaram próximas de zero. Durante a luz, foram pequenas e os ritmos também variaram com a frequência do alvo. A dica dura só meio segundo e a base carece de uma medida independente de atenção por ensaio.

## Reconhecimento das teclas

Cada participante fez 160 ensaios com 40 teclas possíveis. O 04 extrai as medidas e reúne as 40 correlações canônicas (CCA) e os 40 valores de SNR de banda larga. No 05, sorteamos 49 pessoas para desenvolvimento e comparamos cinco seleções nas mesmas cinco partições, com LDA padronizada. O vetor de 80 colunas obteve 69,25% de F1 macro médio, seguido por CCA isolada e RFE (68,72%). A diferença foi pequena frente à variação entre as partições.

No 06, a escala robusta teve o maior F1 entre os SVMs nas 49 pessoas. A LDA padronizada obteve o maior F1 entre os classificadores do vetor de 80 medidas. Como referência, a mesma LDA nas 127 colunas originais atingiu 69,76% de F1 no desenvolvimento, 0,51 ponto percentual acima do vetor compacto.

| Método no teste de 21 pessoas (3.360 ensaios) | Acurácia | F1 macro |
|---|---:|---:|
| Maior CCA por ensaio | 67,08% | 67,23% |
| SVM RBF com escala robusta | 68,54% | 68,81% |
| LDA com padronização | **72,71%** | **73,07%** |

O acerto ao acaso é 2,5%. A avaliação é interna à BETA. Separadamente, no protocolo de calibração individual com três blocos de treino e um de teste por pessoa, o SVM padronizado com as 80 colunas acertou 52,13%.

Na versão anterior, o recorte começava cerca de 130 ms depois do início da luz. Em S1–S15, a janela avançava cerca de 130 ms além do fim da cintilação. Aqui o recorte vai de 0,5 a 2,5 s do registro para todos os participantes.

## Rodar no VS Code

Abra a pasta que contém este README, `requirements.txt` e `beta/` em **Arquivo → Abrir Pasta**. Se recebeu o projeto em ZIP, extraia-o primeiro. Instale as extensões **Python** e **Jupyter**, da Microsoft. Abra um dos arquivos `.ipynb` da pasta `beta/`. [Guia de notebooks no VS Code](https://code.visualstudio.com/docs/datascience/jupyter-notebooks)

**Primeira execução em outro computador.** Use Python 3.10. No terminal integrado do VS Code, na pasta do README, execute os comandos do seu sistema.

**Linux ou macOS**
```bash
python3.10 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

**Windows (PowerShell)**
```powershell
py -3.10 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

1. No canto superior direito do notebook, clique em **Selecionar Kernel → Ambientes Python** e escolha o Python da `.venv`. Um ambiente que já tenha as dependências do projeto também serve.
2. Use **Executar Tudo** para rodar um caderno inteiro ou **Shift+Enter** para avançar célula por célula. Na primeira execução, comece pela primeira célula do caderno. Para refazer o projeto a partir dos sinais brutos, siga a ordem **01 → 02 → 03 → 04 → 05 → 06**.
3. Os caminhos `dados/...` são relativos a `beta/`. Se o kernel procurar dados na pasta errada, ajuste **Jupyter: Notebook File Root** para `${fileDirname}` nas configurações do VS Code e reinicie o kernel.

Para abrir pelo Jupyter no terminal, ative o ambiente virtual e execute:

```bash
cd beta
jupyter notebook
```

### Quais dados levar para a aula?

Os dois ZIPs locais incluem os seis notebooks com as figuras e saídas, os módulos Python e o arquivo de dependências. O **completo (01–06)** permite refazer tudo a partir dos arquivos brutos. O **leve (04–06)** começa nas épocas já filtradas dos 70 participantes. Ele inclui os intermediários para abrir diretamente o 05 ou o 06.

| Para executar | Entradas em `beta/dados/` | O que a etapa produz |
|---|---|---|
| 01 | `brutos/S1.mat` até `S70.mat` | `participantes.csv` e um arquivo por pessoa em `npz/`. |
| 02 | `participantes.csv` e os 70 arquivos de `npz/` | Épocas em `epocas/S1.npz` até `S70.npz` e o exemplo MNE `epocas/S1-epo.fif`. |
| 03 | `epocas/S1-epo.fif` | Curvas de EEG, espectros e picos por tecla no próprio notebook. |
| 04 | `participantes.csv`, `npz/S1.npz` (ordem das frequências) e os 70 arquivos `.npz` de `epocas/` | `features.npz`, `caracteristicas.npz` e `medidas_tutorial.npz`. |
| 05 | `features.npz`, `caracteristicas.npz` e `participantes.csv` | `selecao.npz` com a regra escolhida e os grupos de pessoas. |
| 06 | `features.npz`, `selecao.npz`, `caracteristicas.npz` e `medidas_tutorial.npz` | Métricas, acertos por participante, previsões e matrizes em `resultados/classificacao_06/`. |

Quem clonar o repositório pode baixar a distribuição BETA de 3–100 Hz e colocar os 70 arquivos diretamente em `beta/dados/brutos/`. Os notebooks geram os intermediários nessa mesma árvore de pastas. [Base BETA](http://bci.med.tsinghua.edu.cn/download.html) · [Artigo de Liu et al.](https://doi.org/10.3389/fnins.2020.00627)

## Relação com o SomeFeatures

Seguimos as seis etapas da disciplina. A visualização do professor calcula a média das épocas por condição. No 03, cada condição é uma frequência do teclado BETA. No 04, as 40 correlações canônicas e os 40 valores de SNR de banda larga mantêm a identidade dessas frequências. [Notebooks de referência](https://github.com/bneurd/tutoriais/tree/5e47c2c591e8692dbfcd47207c9da76dc9cbfd50/SomeFeatures)

As quatro funções por canal do exemplo da aula e as nove medidas do exercício fornecem dois vetores de referência. O 04 calcula esses vetores separadamente e o 06 verifica o desempenho de cada um com a mesma LDA. O 05 usa ECDF e ROC AUC para visualizar a separação. No 06, a divisão 70/30 reserva participantes inteiros, e a escala é ajustada em cada treino. [Medidas por canal](beta/medidas_por_canal.py) · [Seletores](beta/selecao.py)
