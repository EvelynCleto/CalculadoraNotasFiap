def calcular_cp_validos(cp1, cp2, cp3):
    cps = [cp1, cp2, cp3]
    cps.remove(min(cps))  # descarta o menor
    return cps  # retorna os 2 CPs válidos


def calcular_media_pccf(cp1, cp2, cp3, sprint1, sprint2):
    # CPs válidos
    cps_validos = calcular_cp_validos(cp1, cp2, cp3)

    # média exata do PCCF segundo FIAP:
    # PCCF = Sprint1 + Sprint2 + CP_valido1 + CP_valido2 / 4
    return (cps_validos[0] + cps_validos[1] + sprint1 + sprint2) / 4


def calcular_ms(media_pccf, gs):
    return (media_pccf * 0.4) + (gs * 0.6)


def situacao_final(media_anual):
    if media_anual < 40:
        return "Reprovado (sem direito a exame)"
    elif media_anual < 60:
        return "Exame"
    else:
        return "Aprovado"


def nota_para_aprovacao(media_anual):
    return 120 - media_anual


# ----------------------------------
# PROGRAMA PRINCIPAL
# ----------------------------------

print("=== Cálculo FIAP ===\n")

# -------- 1º SEMESTRE --------
print("---- 1º Semestre ----")

cp1_1 = float(input("CP1 (0-100): "))
cp2_1 = float(input("CP2 (0-100): "))
cp3_1 = float(input("CP3 (0-100): "))

s1_1 = float(input("Sprint 1 (0-100): "))
s2_1 = float(input("Sprint 2 (0-100): "))

gs1 = float(input("Global Solution (0-100): "))

media_pccf1 = calcular_media_pccf(cp1_1, cp2_1, cp3_1, s1_1, s2_1)
ms1 = calcular_ms(media_pccf1, gs1)

print(f"Média PCCF 1º semestre: {media_pccf1:.2f}")
print(f"MS 1º semestre: {ms1:.2f}\n")

# -------- 2º SEMESTRE --------
print("---- 2º Semestre ----")

cp1_2 = float(input("CP1 (0-100): "))
cp2_2 = float(input("CP2 (0-100): "))
cp3_2 = float(input("CP3 (0-100): "))

s1_2 = float(input("Sprint 1 (0-100): "))
s2_2 = float(input("Sprint 2 (0-100): "))

gs2 = float(input("Global Solution (0-100): "))

media_pccf2 = calcular_media_pccf(cp1_2, cp2_2, cp3_2, s1_2, s2_2)
ms2 = calcular_ms(media_pccf2, gs2)

print(f"Média PCCF 2º semestre: {media_pccf2:.2f}")
print(f"MS 2º semestre: {ms2:.2f}\n")

# -------- MÉDIA ANUAL --------
media_anual = (ms1 * 0.4) + (ms2 * 0.6)

print(f"=== MÉDIA ANUAL: {media_anual:.2f} ===")
print("Situação:", situacao_final(media_anual))

if 40 <= media_anual < 60:
    print(f"Nota necessária no Exame: {nota_para_aprovacao(media_anual):.2f}")
