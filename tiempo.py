from datetime import datetime
import time

while(True):
    ahora = datetime.now()
    print(ahora)
    
    if ahora.second == 30:
        print("Es momento de tirar un hechizo!")

    time.sleep(1)  # Evita que se imprima múltiples veces en el mismo segundo
        