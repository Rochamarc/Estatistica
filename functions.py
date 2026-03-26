# amostragem -> dados
# frequencia absoluta -> numero de vezes que um dado aparece
# frequecia acumulada -> somatório das frequencias anteriores
# frequencia relativa -> proporção da frequencia abs em relação ao total => fi/f_total

class Classe:
    def __init__(self, minimo: float | int, maximo: float | int):
        self.minimo = minimo 
        self.maximo = maximo
        self.alcance = abs(maximo - minimo)
        self.ponto_medio = (maximo + minimo)/2

    def __repr__(self) -> str:
        return f"{self.minimo} - {self.maximo}"


def montar_tabela(amostragem: list, freq_abs: list, freq_rel: list, index=False) -> list[list]:
    """Irá retornar uma tabela contendo:
    Amostragem | Freq. Abs. | Freq. Rel. | Freq. Acumulada 

    Params
    ------
    amostragem: list

    freq_abs: list

    freq_rel: list

    index: bool
    Returns
    -------
    list[[amostragem: int | float | str, frequencia_absoluta: int, frequencia_relativa: float, frequencia_acumulada: int ]]
    """
    n_amostragem = len(amostragem)
    n_freq_abs = len(freq_abs)
    n_freq_rel = len(freq_rel)

    if n_amostragem != n_freq_abs != n_freq_rel:
        raise(ValueError, "As listas não possuem o mesmo número de elementos")
    
    idx = ["X", "Fi", "Fr", "Fac"]

    final = []

    if index:
        final.append(idx)

    for i in range(n_freq_abs):
        if i == 0:
            freq_ac = freq_abs[i]
        else: 
            freq_ac += freq_abs[i]

        point = [
            amostragem[i], freq_abs[i], freq_rel[i], freq_ac
        ]

        freq_ac = point[-1]

        final.append(point)
    
    return final

def arredondar_valor(valor: float, valor_arredondamento: int) -> float:
    if valor_arredondamento == 0:
        return round(valor)
    return round(valor, valor_arredondamento)

def media_aritmetica(valores: list) -> float:
    """
    """
    return sum(valores) / len(valores)

def media_ponderada(valores: list, pesos: list, arredondar_valor=False, valor_arredondamento=0) -> float:
    """
    """
    val = sum(valores) / sum(pesos)
    if arredondar_valor:
        return arredondar_valor(val, valor_arredondamento)
    return val

def frequencia_acumulada(freq_abs: list) -> list[int]:
    """Calcula a frequência acumulada através de uma lista de frequência absoluta
    """

    freq_acumulada = []
    freq_length = len(freq_abs)

    for i in range(freq_length):

        val_abs = freq_abs[i]

        if i == freq_length - 1:
            freq_acumulada.append(freq_ac)
            return freq_acumulada
        
        if i == 0:
            freq_ac = val_abs
        else:
            freq_ac += val_abs

        freq_acumulada.append(freq_ac)

    return freq_acumulada

def dif_media(media: int | float, pontos_medio: list[int | float], 
              arredondar=False, valor_arredondamento=0) -> list[float]:
    """
    """
    if arredondar:
        return [ arredondar_valor(abs(val - media), valor_arredondamento) for val in pontos_medio ]
    return [ abs(val - media) for val in pontos_medio ]


def variancia(media: int | float, pontos_medio: list[int | float], 
              arredondar=False, valor_arredondamento=0) -> list[float]:
    """
    """
    if arredondar:
        return [ round((val - media)**2, valor_arredondamento) for val in pontos_medio ]
    return [ (val - media)**2 for val in pontos_medio ]

def dif_media_pela_freq(freq_abs: list[int | float], dif_media: list[float | int], 
                        arredondar=False, valor_arredondamento=0) -> list[float]:
    """
    """
    if arredondar:
        return [ arredondar_valor(freq_abs[i] * dif_media[i], valor_arredondamento) for i in range(len(freq_abs)) ]
    return [ freq_abs[i] * dif_media[i] for i in range(len(freq_abs)) ]

def desvio_medio(dif_media: list[float], freq_abs: list[int],
                 arredondar=False, valor_arredondamento=0) -> float:
    """
    """
    if arredondar:
        return arredondar_valor(sum(dif_media) / sum(freq_abs), valor_arredondamento)
    return sum(dif_media) / sum(freq_abs)

if __name__ == "__main__":
   c = Classe(1,10)
   print(c)
   print(c.alcance)
   print(c.ponto_medio)