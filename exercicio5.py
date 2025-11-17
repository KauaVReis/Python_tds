VALORCAMISA = 12.50
qtdCamisa = int(input("Digite quantas camisas voce vai comprar "))
if qtdCamisa <= 5:
    print(f"Voce comprou {qtdCamisa} camisas Valor Total: {(qtdCamisa*VALORCAMISA)*0.97}")
elif qtdCamisa > 5 and qtdCamisa < 11:
    print(f"Voce comprou {qtdCamisa} camisas Valor Total: {(qtdCamisa*VALORCAMISA)*0.95}")
else:
    print(f"Voce comprou {qtdCamisa} camisas Valor Total: {(qtdCamisa*VALORCAMISA)*0.93}")

