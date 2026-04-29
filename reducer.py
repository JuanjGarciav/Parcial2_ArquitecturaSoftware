lineasMapper1 = open("./resultadoMapper1.csv", encoding="utf-8").read().splitlines()
lineasMapper2 = open("./resultadoMapper2.csv", encoding="utf-8").read().splitlines()

todasLasLineas = lineasMapper1 + lineasMapper2


p1_mayor = {"alimento": "", "valor": -1}   
p4_mayor = {"alimento": "", "valor": -1}   
p5_lista = []                              

for linea in todasLasLineas:
    if linea.strip() == "":
        continue
    partes = linea.split(",")
    clave  = partes[0]

    if clave == "P1_GRASA":
        valor = float(partes[2])
        if valor > p1_mayor["valor"]:
            p1_mayor = {"alimento": partes[1], "valor": valor}

    elif clave == "P2_VITC":
        valor = float(partes[2])
        if valor > p2_mayor["valor"]:
            p2_mayor = {"alimento": partes[1], "valor": valor}

    elif clave == "P3_TIAMINA":
        p3_total += int(partes[1])

    elif clave == "P4_SUMAVIT":
        valor = float(partes[2])
        if valor > p4_mayor["valor"]:
            p4_mayor = {"alimento": partes[1], "valor": valor}

    elif clave == "P5_FILTRO":
        alim = partes[1]
        if alim not in p5_lista:
            p5_lista.append(alim)

resultado  = "=" * 60 + "\n"
resultado += "   RESULTADOS FINALES - MAP REDUCE\n"
resultado += "   Tablas Nutricionales - Canasta Familiar Panama\n"
resultado += "=" * 60 + "\n\n"

resultado += "1. Alimento con mayor cantidad de GRASAS:\n"
resultado += "   -> {} ({} g)\n\n".format(p1_mayor["alimento"], p1_mayor["valor"])

resultado += "2. Alimento con mayor cantidad de VITAMINA C:\n"
resultado += "   -> {} ({} mg)\n\n".format(p2_mayor["alimento"], p2_mayor["valor"])

resultado += "3. Alimentos con mas de 0.1 g de TIAMINA:\n"
resultado += "   -> {} alimentos\n\n".format(p3_total)

resultado += "4. Alimento con mayor SUMA DE VITAMINAS\n"
resultado += "   (Vit.A + Tiamina + Riboflavina + Niacina + Vit.C):\n"
resultado += "   -> {} ({:.2f} unidades)\n\n".format(p4_mayor["alimento"], p4_mayor["valor"])

resultado += "5. Alimentos con HIERRO > 1 mg y GRASAS < 3 g:\n"
for i, alim in enumerate(p5_lista, 1):
    resultado += "   {}. {}\n".format(i, alim)

resultado += "\n" + "=" * 60 + "\n"

archivo = open("resultadoFinal.txt", "w", encoding="utf-8")
archivo.write(resultado)
archivo.close()

print(resultado)