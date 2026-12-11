"""Medidas por canal usadas como referência na comparação do caderno 06.

As quatro funções do exemplo reproduzem o SomeFeatures (04-features.ipynb).
O vetor complementar calcula variância, RMS e frequências centrais por canal.
"""

import numpy as np
from scipy import signal


def PSD(w):
    ''' definição da função PSD para o sinal no domínio da frequência '''
    return np.abs(w) ** 2


# funcoes de extracao de caracteristicas copiadas do tutorial da aula (somefeatures)

def var(x):
    return np.sum(x ** 2, axis=-1) / (np.prod(x.shape) - 1)

def rms(x):
    return np.sqrt(np.sum(np.abs(x) ** 2, axis=-1) / (np.prod(x.shape) - 1))

def fmd(w):
    return np.sum(PSD(w), axis=-1) / 2

def mmdf(w):
    return np.sum(np.abs(w), axis=-1) / 2


# aplica as 4 funcoes originais da aula nos 9 canais posteriores, gerando 36 colunas por ensaio
def vetor_da_aula(X):
    X_freq = np.fft.fft(X)
    final_data = [var(X), rms(X), fmd(X_freq), mmdf(X_freq)]
    final = np.array(final_data)
    X_ord = final.transpose(1, 2, 0)
    return X_ord.reshape(X_ord.shape[0], X_ord.shape[1] * X_ord.shape[2])


# calcula as 9 medidas complementares do exercicio em unidades fisicas na faixa de 6-80 hz (81 colunas por ensaio)
def frequencias_centrais(pesos, hz):
    total = pesos.sum(axis=-1)
    if np.any(total == 0):
        raise ValueError('Espectro sem energia')
    mediana = hz[np.argmax(np.cumsum(pesos, axis=-1) >= total[..., None]/2, axis=-1)]
    media = (pesos * hz).sum(axis=-1) / total
    return mediana, media

def vetor_complementar(X):
    x = X.astype(float)
    centro = x - x.mean(axis=-1, keepdims=True)
    dif = np.abs(np.diff(x, axis=-1))
    hz, pot = signal.periodogram(centro, fs=250, window='hann', axis=-1)
    faixa = (hz >= 6) & (hz <= 80)
    medidas = [x.var(axis=-1, ddof=1), np.sqrt((x*x).mean(axis=-1)),
               (dif > 1).sum(axis=-1), dif.sum(axis=-1),
               np.count_nonzero(np.diff(np.signbit(centro), axis=-1), axis=-1)]
    medidas.extend(frequencias_centrais(pot[..., faixa], hz[faixa]))
    medidas.extend(frequencias_centrais(np.sqrt(pot[..., faixa]), hz[faixa]))
    return np.stack(medidas, axis=-1).reshape(len(x), -1)
