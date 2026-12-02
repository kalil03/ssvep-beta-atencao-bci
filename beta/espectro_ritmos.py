"""Potências por ensaio, com a média das densidades espectrais dos canais."""
import numpy as np
from scipy.signal import periodogram

BANDAS = {'teta': (4, 8), 'alfa': (8, 13), 'beta': (13, 30),
          'beta1': (13, 15), 'beta2': (15, 20), 'beta3': (20, 30)}


def potencias(sinais, fs=250):
    """Integra a PSD (µV²/Hz) em bandas semiabertas. Entrada (..., canais, tempo) em µV."""
    frequencias, psd = periodogram(sinais, fs=fs, window='hann', axis=-1)
    psd = psd.mean(axis=-2)
    passo = frequencias[1] - frequencias[0]

    def integra(inicio, fim):
        dentro = (frequencias >= inicio) & (frequencias < fim)
        return psd[..., dentro].sum(axis=-1) * passo

    por_banda = {nome: integra(*faixa) for nome, faixa in BANDAS.items()}
    return por_banda, integra(4, 40)


def ritmos(sinais):
    por_banda, total = potencias(sinais)
    relativas = [por_banda[nome] / total for nome in BANDAS]
    tbr = por_banda['teta'] / por_banda['beta']
    return np.stack(relativas + [tbr], axis=-1)
