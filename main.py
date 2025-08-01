from cryptography.fernet import Fernet
import base64
import os
## gAAAAABojAR50aaKY_sadIqY0i9225TqvNYjehuZpIiyynP9S3EGleaYQORrwm4dv5R2FIJZE6b7WyOb56Fz6TFuZkeC3qj8mE9WurNzDMvsYLdZl2rAp9PEQYk6tepWlYWdzxod8A4-
def gerar_chave():
    """Gera uma chave de criptografia e a salva em um arquivo"""
    chave = Fernet.generate_key()
    with open("chave_privada.key", "wb") as arquivo_chave:
        arquivo_chave.write(chave)
    return chave

def carregar_chave():
    """Carrega a chave do arquivo"""
    return open("chave_privada.key", "rb").read()

def criptografar_mensagem(mensagem, chave):
    """Criptografa uma mensagem usando a chave"""
    fernet = Fernet(chave)
    mensagem_criptografada = fernet.encrypt(mensagem.encode())
    return mensagem_criptografada

def descriptografar_mensagem(mensagem_criptografada, chave):
    """Descriptografa uma mensagem usando a chave"""
    fernet = Fernet(chave)
    mensagem_descriptografada = fernet.decrypt(mensagem_criptografada).decode()
    return mensagem_descriptografada

def main():
    # Verifica se já existe uma chave, caso contrário gera uma nova
    if not os.path.exists("chave_privada.key"):
        chave = gerar_chave()
    else:
        chave = carregar_chave()

    # Interface com o usuário
    print("1. Criptografar mensagem")
    print("2. Descriptografar mensagem")
    opcao = input("Escolha uma opção (1/2): ")

    if opcao == "1":
        mensagem = input("Digite a mensagem para criptografar: ")
        mensagem_criptografada = criptografar_mensagem(mensagem, chave)
        print(f"Mensagem criptografada: {mensagem_criptografada.decode()}")

        # Opção para salvar em arquivo
        salvar = input("Deseja salvar em um arquivo? (s/n): ").lower()
        if salvar == 's':
            with open("mensagem_criptografada.txt", "wb") as arquivo:
                arquivo.write(mensagem_criptografada)
            print("Mensagem salva em 'mensagem_criptografada.txt'")

    elif opcao == "2":
        print("1. Digitar a mensagem criptografada")
        print("2. Carregar o arquivo")
        origem = input("Escolha uma opção (1/2): ")
        if origem == "1":
            mensagem_criptografada = input("Digite a mensagem criptografada: ").encode()
        else:
            nome_arquivo = input("Nome do arquivo: ")
            with open(nome_arquivo, "rb") as arquivo:
                mensagem_criptografada = arquivo.read()

        try:
            mensagem_original = descriptografar_mensagem(mensagem_criptografada, chave)
            print(f"Mensagem descriptografada: {mensagem_original}")
        except:
            print("Erro ao descriptografar. Verifique a chave e a mensagem criptografada.")
    else:
        print("Opção inválida.")

if __name__ == "__main__":
    main()