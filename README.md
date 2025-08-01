# Crypto Guard

Uma ferramenta simples para criptografar e descriptografar mensagens usando Python e a biblioteca `cryptography`.

## Requisitos

- Python 3.7 ou superior
- Biblioteca `cryptography`

## Instalação

1. Clone este repositório ou baixe os arquivos.
2. Instale a dependência necessária:
   ```
   pip install cryptography
   ```

## Uso

Execute o script principal:

```
python main.py
```

Você verá o seguinte menu:

```
1. Criptografar mensagem
2. Descriptografar mensagem
Escolha uma opção (1/2):
```

### Criptografar

- Escolha a opção 1.
- Digite a mensagem que deseja criptografar.
- A mensagem criptografada será exibida.
- Você pode optar por salvar a mensagem criptografada em um arquivo.

### Descriptografar

- Escolha a opção 2.
- Escolha se deseja digitar a mensagem criptografada ou carregar de um arquivo.
- A mensagem original será exibida se a chave estiver correta.

## Arquivos gerados

- `chave_privada.key`: chave de criptografia gerada automaticamente.
- `mensagem_criptografada.txt`: arquivo opcional contendo a mensagem criptografada.

## Observações

- Guarde a chave privada com segurança. Sem ela, não será possível descriptografar as mensagens.
- O projeto é apenas para fins educacionais.

## Licença

MIT
