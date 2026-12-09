# SSVEP e ritmo beta como indicadores de atenção em BCI

Trabalho da disciplina OPT098 (Tópicos Especiais em Sistemas de Computação), ministrada pelo Prof. Dr. Rodrigo Hübner na UTFPR Campo Mourão.

Autores: Kalil Nege, Pedro Borges de Araujo e Marlus Zabla Lipsuk.

## Sobre o projeto

O projeto analisa sinais de EEG da base [BETA](http://bci.med.tsinghua.edu.cn/download.html) ([Liu et al., 2020](https://doi.org/10.3389/fnins.2020.00627)), que conta com gravações de 70 participantes em 64 canais usando um teclado virtual de 40 teclas (frequências de 8 a 15,8 Hz, com passo de 0,2 Hz).

Quando uma tecla pisca a uma frequência como 12 Hz, a resposta SSVEP gera picos no espectro em 12 Hz e também em harmônicos como 24 Hz, que cai dentro da banda beta (13–30 Hz). Por isso, os notebooks separam a janela da dica visual (0,5 s antes da luz) e a janela dos primeiros 2 s com estímulo, comparando os ritmos frontais e centrais (beta e razão teta/beta) com a resposta SSVEP nos canais posteriores, além de avaliar a classificação das 40 teclas.

Os notebooks ficam na pasta `beta/` e devem ser executados em ordem:

- [01_carregamento_dados.ipynb](beta/01_carregamento_dados.ipynb): leitura dos arquivos `.mat` da base BETA, inspeção dos canais e conversão para `.npz`.
- [02_pre_processamento.ipynb](beta/02_pre_processamento.ipynb): verificação de ruído de rede, filtragem e separação das épocas (pré-estímulo e estímulo).
- [03_extracao_caracteristicas.ipynb](beta/03_extracao_caracteristicas.ipynb): cálculo de SNR (banda estreita e larga), CCA, potência dos ritmos (usando [espectro_ritmos.py](beta/espectro_ritmos.py)) e demais medidas espectrais e temporais.
- [04_selecao_classificacao.ipynb](beta/04_selecao_classificacao.ipynb): visualização (ECDF e ROC AUC) e seleção de características (`VarianceThreshold`, `SelectKBest` e `RFE`).
- [05_analise_atencao.ipynb](beta/05_analise_atencao.ipynb): análise da relação entre ritmo beta, razão teta/beta e força da resposta SSVEP usando ECDF, ROC AUC e SVM.
- [06_classificacao_final.ipynb](beta/06_classificacao_final.ipynb): classificação das 40 teclas com SVM RBF e comparação dos normalizadores (`StandardScaler`, `MinMaxScaler`, `MaxAbsScaler` e `RobustScaler`).

## Como rodar

O projeto usa Python 3.10 e as dependências listadas em `requirements.txt`.

### 1. Criar ambiente e instalar dependências

Na raiz do repositório, crie uma `.venv` e instale os pacotes:

Linux / macOS:
```bash
python3.10 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Windows (PowerShell):
```powershell
py -3.10 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

### 2. Baixar os dados

Baixe a versão com filtro passa-faixa de 3–100 Hz da [base BETA](http://bci.med.tsinghua.edu.cn/download.html) e coloque os arquivos `S1.mat` até `S70.mat` em `beta/dados/brutos/`.

### 3. Executar os notebooks

Abra o Jupyter na pasta `beta/` (ou abra a pasta do projeto no VS Code selecionando o kernel da `.venv`):

```bash
cd beta
jupyter notebook
```

Rode os notebooks de `01` a `06` em sequência, pois cada etapa salva arquivos intermediários em `beta/dados/` usados pelos notebooks seguintes.

Se rodar pelo VS Code e der erro de arquivo não encontrado em `dados/...`, ajuste a configuração `Jupyter: Notebook File Root` para `${fileDirname}` e reinicie o kernel.
