import random
import time
from datetime import datetime

print('Sistema iniciando...')
time.sleep(2)

print('Calma o computador da lenda é lento...')
time.sleep(5)

print('Tudo pronto!')
time.sleep(1)

for i in range(3):
    numero = random.randint(1,100)

    print('Número escolhido: ',numero)

agora = datetime.now()

print('Horário: ',agora)

