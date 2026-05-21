import multiprocessing
import random

x: int = 0

def init(valor):
    global x

    x = valor

def threads(id, saltos):
    global x

    s = 0
    print (f'O sapo {id} deu a largada.')

    for salto in saltos:
        print (f'O sapo {id} deu um salto de {salto} cm de distância.')

        s = s + salto
        print (f'O sapo {id} percorreu {s} cm até agora.')

    x.value = x.value + 1
    print (f'O sapo {id} chegou ao final em {x.value}° colocado.')

def main():
    processos = 5
    params = [0] * processos

    for n in range(5):
        vetor = [0] * 30
        id = n + 1
        saltos = 0
        i = -1

        while (saltos < 30):
            i = i + 1
            vetor[i] = random.randint(1, 5)
            saltos = saltos + vetor[i]
        params[n] = (id, vetor[:i])
    val = multiprocessing.Value('i', 0)

    with multiprocessing.Pool(processes=processos, initializer=init, initargs=(val, )) as pool:
        pool.starmap(threads, params)

if __name__ == '__main__':
    main()