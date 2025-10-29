def invertir_texto(texto):
    
    return texto[::-1]



if __name__ == "__main__":
    texto_usuario = input("Escribí un texto: ")
    texto_invertido = invertir_texto(texto_usuario)
    print("Texto invertido:", texto_invertido)
