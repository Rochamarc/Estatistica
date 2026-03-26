from functions import Classe, frequencia_acumulada, media_ponderada, dif_media, dif_media_pela_freq, desvio_medio
from random import randint 
import pandas as pd 

classes = [
	Classe(0,10),
	Classe(10,20),
	Classe(20,30),
	Classe(30,40),
	Classe(40,50)
]


p_medio = [ val.ponto_medio for val in classes ]
f_abs = [ randint(0,30) for _ in range(5) ]
f_acu = frequencia_acumulada(f_abs)
media = media_ponderada(p_medio, f_abs)
d_media = dif_media(media, f_abs)
d_media_freq = dif_media_pela_freq(f_abs, d_media)
d_medio = desvio_medio(d_media_freq, f_abs)

# Relatorio
lista = {
    "Classe": classes, 
    "Fi": f_abs, 
    "Fac": f_acu,
    "Xi": p_medio, 
    "|Xi - X|": d_media, 
    "|Xi - X| * Fi": d_media_freq
}

df = pd.DataFrame(lista, index=None)
print(df)

print(media)
print(d_medio)  