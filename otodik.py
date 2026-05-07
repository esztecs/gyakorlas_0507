import asyncio


async def feladat(szam):
    print(f"Feladat {szam} elindult")

    await asyncio.sleep(1)

    return f"Feladat {szam} kész"


async def main():

    eredmenyek = await asyncio.gather(
        feladat(1),
        feladat(2),
        feladat(3)
    )

    print("\nEredmények:")
    for eredmeny in eredmenyek:
        print(eredmeny)



asyncio.run(main())