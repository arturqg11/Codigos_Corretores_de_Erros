import random
import math

def gerar_elemento(
    alfabeto: list,
    tamanho: int
)-> str:

    """
    Recebe uma lista contendo um alfabeto e um inteiro representando o tamanho do elemento código. 
    Retorna um elemento aleatório de um código(str)gerado apartir do alfabeto.
    """

    elemento = ''

    for _ in range(1, tamanho+1):
        a = random.choice(alfabeto)

        elemento = elemento + str(a)

    return elemento

def gerar_codigo(
    alfabeto: list,
    n: int,
    tam: int,
    sem_repeticao: bool = False
) -> list:
    
    """
    Recebe um alfabeto (lista de str), o número de elementos do código
    e o tamanho dos elementos do código. Retorna uma lista gerada
    aleatoriamente.
    """
    codigo = []

    if sem_repeticao:
        max_possiveis = len(alfabeto) ** tam
        if n > max_possiveis:
            raise ValueError("Não é possível gerar n elementos únicos com esse alfabeto e tamanho.")

        usados = set()
        while len(codigo) < n:
            e = gerar_elemento(alfabeto, tam)
            
            if e not in usados:
                usados.add(e)
                codigo.append(e)
    else:
        for _ in range(n):
            codigo.append(gerar_elemento(alfabeto, tam))

    return codigo

def distancia(
    c1: str,
    c2: str
)-> int:

    """
    Recebe dois elementos de um código e calcula a distância de Hamming entre eles.
    """

    if len(c1) != len(c2):
        return print('Os elementos devem ter o mesmo tamanho')

    d = 0

    for i in range(len(c1)):
        if c1[i] != c2[i]:
            d += 1

    return d

def distancia_min(
    codigo: list
)-> int:

    """
    Recebe uma lista que contem um código(str) e retorna a distancia mínima(int)
    de acordo com a métrica de Hamming.
    """

    distancias = [] 

    for i in range(len(codigo)-1):
        for j in range(i+1, len(codigo)):
            distancias.append(distancia(codigo[i], codigo[j]))

    return min(distancias)

def detec_correc(
    codigo: list
)-> tuple:

    """
    Recebe um código(lista de str). 
    Retorna uma tupla(capacidade de detecção, capacidade de correção) 
    """

    d = distancia_min(codigo)
    detec = d - 1

    k = math.floor(detec / 2)

    return (detec, k)