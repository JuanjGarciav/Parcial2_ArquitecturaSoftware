lineas = open("./DatosNutricionalesParte1.csv", encoding="utf-8").read().splitlines()


mayor_grasa      = {"alimento": "", "valor": -1} 
mayor_vitC       = {"alimento": "", "valor": -1}   
contador_tiamina = 0                                
mayor_suma_vit   = {"alimento": "", "valor": -1}   
filtro_hierro_grasa = []                            

for linea in lineas:
    p = linea.split(";")
    alimento = p[1].strip()
    grasas   = float(p[4])
    hierro   = float(p[6])
    vitA     = float(p[7])
    tiamina  = float(p[8])
    ribofla  = float(p[9])
    niacina  = float(p[10])
    vitC     = float(p[11])


    if grasas > mayor_grasa["valor"]:
        mayor_grasa = {"alimento": alimento, "valor": grasas}

  
    if vitC > mayor_vitC["valor"]:
        mayor_vitC = {"alimento": alimento, "valor": vitC}


    if tiamina > 0.1:
        contador_tiamina += 1


    suma = vitA + tiamina + ribofla + niacina + vitC
    if suma > mayor_suma_vit["valor"]:
        mayor_suma_vit = {"alimento": alimento, "valor": suma}


    if hierro > 1 and grasas < 3:
        filtro_hierro_grasa.append(alimento)


resultado = ""
resultado += "P1_GRASA,{},{}\n".format(mayor_grasa["alimento"], mayor_grasa["valor"])
resultado += "P2_VITC,{},{}\n".format(mayor_vitC["alimento"], mayor_vitC["valor"])
resultado += "P3_TIAMINA,{}\n".format(contador_tiamina)
resultado += "P4_SUMAVIT,{},{}\n".format(mayor_suma_vit["alimento"], mayor_suma_vit["valor"])
for alim in filtro_hierro_grasa:
    resultado += "P5_FILTRO,{}\n".format(alim)

archivo = open("resultadoMapper1.csv", "w", encoding="utf-8")
archivo.write(resultado)
archivo.close()

print("=== Mapper 1 finalizado ===")
print("P1 Mayor grasas     :", mayor_grasa)
print("P2 Mayor vitamina C :", mayor_vitC)
print("P3 Tiamina > 0.1    :", contador_tiamina, "alimentos")
print("P4 Mayor suma vit.  :", mayor_suma_vit)
print("P5 Hierro>1/Grasas<3:", filtro_hierro_grasa)