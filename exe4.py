print("CONSULTA DE DDD DOS ESTADOS BRASILEIROS")
print()

ddd = input("Informe o DD: ")

if ddd in ["11", "12", "13", "14", "15", "16", "17", "18", "19"]:
    print("Estado: São Paulo (SP)")

elif ddd in ["21", "22", "24"]:
    print("Estado: Rio de Janeiro (RJ)")

elif ddd in ["27", "28"]:
    print("Estado: Espírito Santo (ES)")

elif ddd in ["31", "32", "33", "34", "35", "37", "38"]:
    print("Estado: Minas Gerais (MG)")

elif ddd in ["41", "42", "43", "44", "45", "46"]:
    print("Estado: Paraná (PR)")

elif ddd in ["47", "48", "49"]:
    print("Estado: Santa Catarina (SC)")

elif ddd in ["51", "53", "54", "55"]:
    print("Estado: Rio Grande do Sul (RS)")

elif ddd in ["61"]:
    print("Estado: Distrito Federal (DF)")

elif ddd in ["62", "64"]:
    print("Estado: Goiás (GO)")

elif ddd in ["63"]:
    print("Estado: Tocantins (TO)")

elif ddd in ["65", "66"]:
    print("Estado: Mato Grosso (MT)")

elif ddd in ["67"]:
    print("Estado: Mato Grosso do Sul (MS)")

elif ddd in ["68"]:
    print("Estado: Acre (AC)")

elif ddd in ["69"]:
    print("Estado: Rondônia (RO)")

elif ddd in ["71", "73", "74", "75", "77"]:
    print("Estado: Bahia (BA)")

elif ddd in ["79"]:
    print("Estado: Sergipe (SE)")

elif ddd in ["81", "87"]:
    print("Estado: Pernambuco (PE)")

elif ddd in ["82"]:
    print("Estado: Alagoas (AL)")

elif ddd in ["83"]:
    print("Estado: Paraíba (PB)")

elif ddd in ["84"]:
    print("Estado: Rio Grande do Norte (RN)")

elif ddd in ["85", "88"]:
    print("Estado: Ceará (CE)")

elif ddd in ["86", "89"]:
    print("Estado: Piauí (PI)")

elif ddd in ["91", "93", "94"]:
    print("Estado: Pará (PA)")

elif ddd in ["92", "97"]:
    print("Estado: Amazonas (AM)")

elif ddd in ["95"]:
    print("Estado: Roraima (RR)")

elif ddd in ["96"]:
    print("Estado: Amapá (AP)")

elif ddd in ["98", "99"]:
    print("Estado: Maranhão (MA)")

else:
    print("DDD inválido!")