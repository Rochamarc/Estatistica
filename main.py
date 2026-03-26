import pandas as pd
from functions import *

classes = [ Classe(i*10, (i+1)*10) for i in range(10) ]
fi = [ 3, 7, 15, 28, 40, 50, 31, 17, 5, 4 ]
xi = [ int(classe.ponto_medio) for classe in classes ]
media = media_ponderada([ xi[i] * fi[i] for i in range(len(fi)) ], fi)

d_media = dif_media(media, xi, arredondar=True, valor_arredondamento=2)
d_media_freq = dif_media_pela_freq(fi, d_media, arredondar=True, valor_arredondamento=1)
d_medio = desvio_medio(d_media_freq, fi)


df = pd.