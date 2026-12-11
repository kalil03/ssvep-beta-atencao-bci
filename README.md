# SSVEP e ritmo beta como indicadores de atenção em BCI

Trabalho da disciplina OPT098 (Tópicos Especiais em Sistemas de Computação), ministrada pelo Prof. Dr. Rodrigo Hübner na UTFPR Campo Mourão.

Autores: Kalil Nege, Pedro Borges de Araujo e Marlus Zabla Lipsuk.

## Sobre o projeto

O projeto analisa sinais de EEG da base [BETA](http://bci.med.tsinghua.edu.cn/download.html) ([Liu et al., 2020](https://doi.org/10.3389/fnins.2020.00627)), que conta com gravações de 70 participantes em 64 canais usando um teclado virtual de 40 teclas (frequências de 8 a 15,8 Hz, com passo de 0,2 Hz).

Quando uma tecla pisca a uma frequência como 12 Hz, a resposta SSVEP gera picos no espectro em 12 Hz e também em harmônicos como 24 Hz, que cai dentro da banda beta (13–30 Hz). Por isso, os notebooks separam a janela da dica visual (0,5 s antes da luz) e a janela dos primeiros 2 s com estímulo, comparando os ritmos frontais e centrais (beta e razão teta/beta) com a resposta SSVEP nos canais posteriores, além de avaliar a classificação das 40 teclas.

## Notebooks

| Etapa | BETA |
|---|---|
| 01 · Carregamento | [Ordem das teclas e escolha dos canais](beta/01_carregamento_dados.ipynb) |
| 02 · Pré-processamento | [Dica de 0,5 s e primeiros 2 s de luz](beta/02_pre_processamento.ipynb) |
| 03 · Características | [Resposta posterior e ritmos frontais e centrais](beta/03_extracao_caracteristicas.ipynb) |
| 04 · Features | [Um vetor de 80 medidas por ensaio](beta/04_features.ipynb) |
| 05 · Visualização e seleção | [ECDF, ROC AUC, escolha das colunas e análise dos ritmos](beta/05_visualizacao_selecao.ipynb) |
| 06 · Classificação final | [Normalização, SVM e LDA em participantes reservados](beta/06_classificacao_final.ipynb) |

## O que encontramos

No caderno 05 calculamos, para cada participante, a correlação de Spearman entre os ritmos e a relação sinal-ruído de banda estreita do SSVEP no mesmo ensaio. A tabela mostra a mediana das 70 correlações. Essa análise descritiva é independente da seleção do vetor para reconhecer teclas.

| Momento da medida dos ritmos | Beta relativo | Razão teta/beta |
|---|---:|---:|
| Durante a dica | +0,010 | +0,011 |
| Durante a luz | +0,036 | −0,042 |

Antes da luz, as duas associações ficaram próximas de zero. Durante a luz, foram pequenas e os ritmos também variaram com a frequência do alvo. A dica dura só meio segundo e a base carece de uma medida independente de atenção por ensaio.

## Reconhecimento das teclas

Cada participante fez 160 ensaios com 40 teclas possíveis. O vetor do 04 reúne as 40 correlações canônicas (CCA) e os 40 valores de SNR de banda larga. No 05, sorteamos 49 pessoas para desenvolvimento e comparamos cinco seleções nas mesmas cinco partições, com LDA padronizada. O vetor de 80 colunas obteve 69,25% de F1 macro médio, seguido por CCA isolada e RFE (68,72%). A diferença foi pequena frente à variação entre as partições.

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

Os pacotes de aula incluem este README, os seis notebooks com as saídas salvas, os módulos de ritmos e de seleção e as dependências em `requirements.txt`. O pacote **completo (01–06)** contém os arquivos brutos e as entradas intermediárias dos 70 participantes. Ele permite abrir qualquer caderno e rodar a partir da primeira célula. O pacote **leve (04–06)** contém apenas as entradas para reexecutar os três cadernos finais. Ambos permitem consultar as figuras salvas de todos os cadernos. Os ZIPs de aula são distribuídos separadamente do GitHub.

| Para executar | Entradas esperadas dentro de `beta/dados/` |
|---|---|
| 01 · Carregamento | `brutos/S1.mat` até `brutos/S70.mat` |
| 02 · Pré-processamento | `participantes.csv` e `npz/S1.npz` até `npz/S70.npz` |
| 03 · Extração | `participantes.csv`, `npz/S1.npz` (frequências) e `epocas/S1.npz` até `epocas/S70.npz` |
| 04 · Features | `caracteristicas.npz` (gerado no 03) |
| 05 · Visualização e seleção | `features.npz` (04), `caracteristicas.npz` e `participantes.csv` |
| 06 · Normalização e classificação | `features.npz` (04), `selecao.npz` (05), `caracteristicas.npz` e `medidas_tutorial.npz` (03) |

Quem clonar o repositório pode baixar a distribuição BETA de 3–100 Hz e colocar os 70 arquivos diretamente em `beta/dados/brutos/`. Os notebooks geram os intermediários nessa mesma árvore de pastas. [Base BETA](http://bci.med.tsinghua.edu.cn/download.html) · [Artigo de Liu et al.](https://doi.org/10.3389/fnins.2020.00627)

O roteiro de carregamento, pré-processamento, extração e seleção segue os [exemplos da disciplina](https://github.com/bneurd/tutoriais/tree/main/SomeFeatures).

## Correspondência com as aulas

| SomeFeatures | Onde abrir no projeto | Código e escolhas da BETA |
|---|---|---|
| 01 · Carregamento | BETA 01 e 02 | Leitura com `loadmat`, organização dos eixos, `mne.create_info` e `mne.EpochsArray`. Na BETA cada arquivo já separa os 4 blocos e as 40 teclas. |
| 02 e 03 · Filtragem e visualização | BETA 02 | Comparação no tempo, `epochs.copy().filter(..., method='iir')` de 1 a 30 Hz e `.average()` por estímulo. O processamento posterior para SSVEP usa 6–80 Hz para incluir harmônicos. |
| 04 · Características | BETA 03 e 04 | As funções `PSD`, `var`, `rms`, `fmd` e `mmdf` vêm do código da aula. FFT no eixo temporal e reorganização por canal produzem 36 colunas de referência. As nove medidas do exercício geram 81 colunas separadas. O 04 organiza as medidas específicas de SSVEP para a classificação. |
| 05 · Seleção | BETA 05 | ECDF, transformação signed log1p, ROC AUC e separabilidade independente da direção. Comparamos cada tecla com as demais. O projeto também testa RFE, variância e seleção pelo teste F. |
| 06 · Classificação | BETA 06 | SVM RBF com gamma em escala, divisão 70/30 e as quatro escalas da aula. Sorteamos pessoas inteiras, fixamos a semente e ajustamos cada escala só no treino. |

As diferenças de cálculo entre o exemplo da aula e as definições físicas estão documentadas no 03. A demonstração usa exatamente as quatro funções do professor. A análise complementar produz as medianas espectrais em Hz a partir da soma acumulada. [Versão do SomeFeatures consultada](https://github.com/bneurd/tutoriais/tree/5e47c2c591e8692dbfcd47207c9da76dc9cbfd50/SomeFeatures)

O caderno 06 grava as métricas, as previsões, as matrizes de confusão e os acertos por participante em `beta/dados/resultados/classificacao_06/`. As figuras da apresentação estão incorporadas em Markdown.
