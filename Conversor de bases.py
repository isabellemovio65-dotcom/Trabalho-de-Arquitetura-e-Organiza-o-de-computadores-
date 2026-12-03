def para_base(n: int, base: int) -> str:
    # Divisões sucessivas pela base de destino
    simbolos = "0123456789ABCDEF"
    if n == 0:
        return "0"
    partes = []
    while n > 0:
        partes.append(simbolos[n % base])
        n //= base
    return "".join(reversed(partes))


def converter_binario(binario_str: str) -> dict[str, str]:
    s = binario_str.strip()
    if not s:
        raise ValueError("Entrada vazia.")

    negativo = s.startswith("-")
    digitos = s[1:] if negativo else s

    if not digitos or not all(ch in "01" for ch in digitos):
        raise ValueError("Informe um número binário válido (apenas 0 e 1).")

    # Binário -> decimal pela soma das potências de 2
    valor_abs = 0
    for ch in digitos:
        valor_abs = valor_abs * 2 + (1 if ch == "1" else 0)
    sinal = "-" if negativo else ""

    # Base 4 por divisões sucessivas
    if valor_abs == 0:
        base4_abs = "0"
    else:
        n = valor_abs
        partes_base4 = []
        while n > 0:
            partes_base4.append(str(n % 4))
            n //= 4
        base4_abs = "".join(reversed(partes_base4))

    return {
        "binario": f"{sinal}{digitos}",
        "decimal": f"{sinal}{valor_abs}",
        "hexadecimal": f"{sinal}{para_base(valor_abs, 16)}",
        "base_8": f"{sinal}{para_base(valor_abs, 8)}",
        "base_4": f"{sinal}{base4_abs}",
    }


def main() -> None:
    entrada = input("Digite um número binário: ")
    try:
        resultado = converter_binario(entrada)
        print(f"Binário (base 2):      {resultado['binario']}")
        print(f"Decimal (base 10):     {resultado['decimal']}")
        print(f"Hexadecimal (base 16): {resultado['hexadecimal']}")
        print(f"Octal (base 8):        {resultado['base_8']}")
        print(f"Quaternário (base 4):  {resultado['base_4']}")
    except ValueError as erro:
        print(f"Erro: {erro}")


if __name__ == "__main__":
    main()
