# SSVEP e ritmo beta como indicadores de atenção em BCI

Kalil Nege, Pedro Borges de Araujo e Marlus Zabla Lipsuk

OPT098 – Tópicos Especiais em Sistemas de Computação · Prof. Dr. Rodrigo Hübner · UTFPR Campo Mourão

Quando uma tecla pisca a 12 Hz, o EEG pode apresentar picos em 12, 24 e 36 Hz. Essa resposta visual periódica é o SSVEP. O pico de 24 Hz cai na banda beta (13–30 Hz). Isso dificulta interpretar o beta medido enquanto a luz pisca.

Na base BETA medimos os ritmos em canais frontais e centrais durante a dica de 0,5 s e a resposta visual em canais posteriores nos primeiros 2 s de luz. Nos ensaios em que uma pessoa apresenta mais beta durante a dica, a resposta visual dela costuma ser mais forte logo depois?

## Notebooks

| Etapa | BETA |
|---|---|
| 01 · Carregamento | [Ordem das teclas e escolha dos canais](beta/01_carregamento_dados.ipynb) |
| 02 · Pré-processamento | [Dica de 0,5 s e primeiros 2 s de luz](beta/02_pre_processamento.ipynb) |
| 03 · Características | [Resposta posterior e ritmos frontais e centrais](beta/03_extracao_caracteristicas.ipynb) |
| 04 · Seleção e classificação | [Teste por bloco e por participante](beta/04_selecao_classificacao.ipynb) |
| 05 · Ritmos e resposta visual | [O que muda antes e durante a luz?](beta/05_analise_atencao.ipynb) |

## O que encontramos

No caderno 05 calculamos, para cada participante, a correlação de Spearman entre os ritmos e a relação sinal-ruído de banda estreita do SSVEP no mesmo ensaio. A tabela mostra a mediana das 70 correlações.

| Momento da medida dos ritmos | Beta relativo | Razão teta/beta |
|---|---:|---:|
| Durante a dica | +0,010 | +0,011 |
| Durante a luz | +0,036 | −0,042 |

Antes da luz, as duas associações ficaram próximas de zero. Durante a luz, foram pequenas e os ritmos também variaram com a frequência do alvo. A dica dura só meio segundo e a base carece de uma medida independente de atenção por ensaio.

## Reconhecimento das teclas

Cada participante fez 160 ensaios com 40 teclas possíveis. No caderno 04, o voto por CCA acertou 64,4% dos alvos. Na validação entre participantes, o SVM acertou 65,5% com as medidas de SSVEP e 2,7% só com os ritmos. O acerto esperado ao acaso é 2,5%.

Na versão anterior, o recorte começava cerca de 130 ms depois do início da luz. Em S1–S15, a janela avançava cerca de 130 ms além do fim da cintilação. Aqui o recorte vai de 0,5 a 2,5 s do registro para todos os participantes.

## Como reproduzir

Usamos Python 3.10 e as versões de bibliotecas registradas em requirements.txt. Na raiz do projeto, execute os comandos abaixo.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
jupyter notebook
```

1. Para o BETA, use a distribuição com passa-faixa de 3–100 Hz. Coloque os arquivos de `S1.mat` a `S70.mat` diretamente em `beta/dados/brutos/`. [Base BETA](http://bci.med.tsinghua.edu.cn/download.html) · [Artigo de Liu et al.](https://doi.org/10.3389/fnins.2020.00627)
2. Execute os notebooks 01 a 05 em ordem na pasta `beta/`, junto do módulo `espectro_ritmos.py`. Os dados e as características ficam em `beta/dados/`.

O roteiro de carregamento, pré-processamento, extração e seleção segue os [exemplos da disciplina](https://github.com/bneurd/tutoriais/tree/main/SomeFeatures).
