import logging

logging.basicConfig(level=logging.DEBUG)

for i in range(1, 6):
    logging.debug(f"Az aktuális szám az {i}")

    if i % 2 == 0:
        logging.info(f"A {i} az páros szám")


