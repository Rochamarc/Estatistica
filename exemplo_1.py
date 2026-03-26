from functions import montar_tabela, frequencia_acumulada

import pandas as pd 


X = [ 4,5,6,7,8,9,10,11,12,13,14 ]
Fi = [ 0, 60, 150, 310, 590, 420, 230, 150, 60, 28, 2 ]
Fr = [ fi/sum(Fi) for fi in X ]
Fac = frequencia_acumulada(Fi)

tabela = montar_tabela(X, Fi, Fr)
df = pd.DataFrame(tabela, columns=(["X", "Fi", "Fr", "Fac"]))

# Data frame com os valores totais
X.append(0) # Manter o mesmo length em todas as listas
Fi.append(sum(Fi)) # tem que dar 2000
Fr.append(sum(Fr)) # tem que dar 1