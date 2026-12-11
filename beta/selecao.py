"""Seletores usados nos cadernos 05 e 06, na ordem das colunas do 04."""

import numpy as np
from sklearn.compose import ColumnTransformer
from sklearn.feature_selection import RFE, SelectKBest, VarianceThreshold, f_classif
from sklearn.svm import LinearSVC


def seletores(nomes):
    # O prefixo identifica as 40 colunas de uma mesma medida.
    def familia(prefixo):
        indices = np.flatnonzero(np.char.startswith(nomes, prefixo))
        return ColumnTransformer([("familia", "passthrough", indices)])

    # O teste F avalia cada coluna separadamente. O RFE usa os pesos de um SVM linear.
    return {
        "CCA": familia("cca_"),
        "SNR larga": familia("snr_l_"),
        "CCA + SNR larga": VarianceThreshold(),
        "Teste F (40)": SelectKBest(f_classif, k=40),
        "RFE (40)": RFE(LinearSVC(C=0.1, dual=False, random_state=0),
                        n_features_to_select=40, step=0.1),
    }
