#!/usr/bin/env python3
# Un relojito de consola. Nada interesante aquí.
import time
while True:
    print(time.strftime("%H:%M:%S"), end="\r"); time.sleep(1)
