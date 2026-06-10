unidade = ["um","dois","tres","quatro","cinco","seis","sete","oito","nove","dez"]
dezena = ["vinte","trinta","quarenta","cinquenta","sessenta","setenta","oitenta","noventa",]
dezena2 = ["onze","doze","treze","quatorze","quinze","dezesseis","dezessete","dezoito","dezenove",]
centena = ["cento","duzentos","trezentos","quatrocentos","quinhentos","seiscentos","setecentos","oitocentos","novecentos",]
cem = "cem"
mil = "mil"
milhao = ["milhao", "milhoes"]
bilhao = ["bilhao", "bilhoes"]
trilhao = ["trilhao", "trilhoes"]
quatrilhao = ["quatrilhao", "quatrilhoes"]


def extenso(num):
    if num == 0:
        return "zero"
    elif num <= 10:
        return unidade[num - 1]
    elif num > 10 and num <= 19:
        return dezena2[num - 11]
    elif num > 19 and num < 100:
        if num % 10 == 0:
            return dezena[(num // 10) - 2]
        return dezena[(num // 10) - 2] + " e " + unidade[num % 10 - 1]
    elif num == 100:
        return cem
    elif num > 100 and num <= 999:
        numero_string = str(num)
        numero_centena = int(numero_string[0])
        numero_dezena = int(numero_string[1] + numero_string[2])
        if numero_dezena == 0:
            return centena[numero_centena - 1]
        elif numero_dezena <= 10:
            return centena[numero_centena - 1] + " e " + unidade[numero_dezena - 1]
        elif numero_dezena > 10 and numero_dezena <= 19:
            return centena[numero_centena - 1] + " e " + dezena2[numero_dezena - 11]
        elif numero_dezena > 19:
            if numero_dezena % 10 == 0:
                return centena[numero_centena - 1] + " e " + dezena[(numero_dezena // 10) - 2]
            return (centena[numero_centena - 1] + " e " + dezena[(numero_dezena // 10) - 2] + " e " + unidade[numero_dezena % 10 - 1])
    elif num >= 1000 and num < 1000000:
        milhar = num // 1000
        resto = num % 1000
        if milhar == 1:
            parte_mil = mil
        else:
            parte_mil = extenso(milhar) + " " + mil
        if resto == 0:
            return parte_mil
        return parte_mil + " " + extenso(resto)
    elif num >= 1000000 and num < 1000000000:
        milhoes = num // 1000000
        resto = num % 1000000
        if milhoes == 1:
            parte_milhao = extenso(milhoes) + " " + milhao[0]
        else:
            parte_milhao = extenso(milhoes) + " " + milhao[1]
        if resto == 0:
            return parte_milhao
        return parte_milhao + " " + extenso(resto)
    elif num >= 1000000000 and num < 1000000000000:
        bilhoes = num // 1000000000
        resto = num % 1000000000
        if bilhoes == 1:
            parte_bilhao = extenso(bilhoes) + " " + bilhao[0]
        else:
            parte_bilhao = extenso(bilhoes) + " " + bilhao[1]
        if resto == 0:
            return parte_bilhao
        return parte_bilhao + " " + extenso(resto)
    elif num >= 1000000000000 and num < 1000000000000000:
        trilhoes = num // 1000000000000
        resto = num % 1000000000000
        if trilhoes == 1:
            parte_trilhao = extenso(trilhoes) + " " + trilhao[0]
        else:
            parte_trilhao = extenso(trilhoes) + " " + trilhao[1]
        if resto == 0:
            return parte_trilhao
        return parte_trilhao + " " + extenso(resto)
    elif num >= 1000000000000000:
        quatrilhoes = num // 1000000000000000
        resto = num % 1000000000000000
        if quatrilhoes == 1:
            parte_quatrilhao = extenso(quatrilhoes) + " " + quatrilhao[0]
        else:
            parte_quatrilhao = extenso(quatrilhoes) + " " + quatrilhao[1]
        if resto == 0:
            return parte_quatrilhao
        return parte_quatrilhao + " " + extenso(resto)
















