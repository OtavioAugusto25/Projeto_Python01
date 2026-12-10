import os

restaurantes = [
    {"nome": "Pizza hut", "categoria": "Italiana", "avaliações": [], "ativo": False},
    {"nome": "Hamburguer", "categoria": "Americana", "avaliações": [], "ativo": True},
    {"nome": "Lá mexicana", "categoria": "Mexicana", "avaliações": [], "ativo": True},
]


def exibir_nome_do_programa():
    print("Pede já")


def exibir_opcoes():
    """Exíbi as opções para o usuário"""
    print("1. Cadastrar restaurante")
    print("2. Listar restaurantes")
    print("3. Alternar estado do restaurante")
    print("4. Buscar restaurante")
    print("5. Avaliar Restaurantes")
    print("6. Sair\n")


def escolher_opcao():
    """Onde o usuário escolhe a opção desejada, e o programa executa a ação correspondente"""
    try:
        opcao_escolhida = int(input("Escolha uma opção: "))

        if opcao_escolhida == 1:
            cadastrar_novo_restaurante()
        elif opcao_escolhida == 2:
            listar_restaurantes()
        elif opcao_escolhida == 3:
            alternar_estado_do_restaurante()
        elif opcao_escolhida == 4:
            buscar_restaurante()
        elif opcao_escolhida == 5:
            avaliar_restaurante()
        elif opcao_escolhida == 6:
            finalizar_app()
        else:
            opcao_invalida()
    except Exception as e:
        print(f"Erro encontrado: {e}")
        voltar_ao_menu_principal()


def finalizar_app():
    """vai limpar a tela e finalizar o app caso o usuário escolha a opção 4"""
    os.system("cls")
    print("Obrigado por escolher a Pede já! :)")


def exibir_subtitulo(texto):
    """Essa função exíbi o subtitulo em outras funções"""
    os.system("cls")
    linha = "*" * (len(texto))
    print(linha)
    print(texto)
    print(linha)
    print()


def avaliar_restaurante():
    os.system("cls")
    exibir_subtitulo("Avaliar restaurantes")
    for indice, restaurante in enumerate(restaurantes, start=1):
        print(indice, "-", restaurante["nome"])

    avaliacao_restaurante = int(input("Qual restaurante gostaria de avaliar? "))
    os.system("cls")

    restaurante_selecionado = restaurantes[avaliacao_restaurante - 1]
    print(restaurante_selecionado["nome"])
    nota_restaurante = int(input("Dê sua avaliação entre 1-5 estrelas\n"))

    if nota_restaurante > 5 or nota_restaurante < 1:
        print("Nota inválida, digite novamente")
    else:
        restaurante_selecionado["avaliações"].append(nota_restaurante)
        print("Avaliação registrada com sucesso!")
    voltar_ao_menu_principal()


def buscar_restaurante():
    """Função responsável Por buscar nome de restaurantes que o usúario digitar
    inputs:
    - Nome do restaurante que o usúario digitar

    outputs:
    -Se o restaurante esyiver cadastrado retorna o nome do restaurante, categoria,



    """
    os.system("cls")
    exibir_subtitulo("Buscar por restaurantes")
    nome_busca = input("Digite o nome do restaurante: ")
    restaurante_encontrado = False

    for restaurante in restaurantes:
        if nome_busca.strip().lower() == restaurante["nome"].strip().lower():
            categoria = restaurante["categoria"]
            media = calcular_media_restaurante(restaurante["avaliações"])
            ativo = "Ativado" if restaurante["ativo"] else "Desativado"
            restaurante_encontrado = True
            print(
                f"Restaurante: {nome_busca} | Categoria: {categoria} | Status: {ativo} | Média de avaliações: {media}"
            )
            break
    else:
        print("Restaurante não encontrado")
    voltar_ao_menu_principal()


def cadastrar_novo_restaurante():
    """Essa função cadastra um novo restaurante

    inputs:
    - Nome do restaurante que deseja cadatras
    - Categoria do restaurante cadastrado

    outputs:
    - Adiciona um novo restaurante a lista de restaurante

    """
    os.system("cls")
    exibir_subtitulo("Cadastro de restaurante")
    nome_restaurante = input("Digite o nome do restaurante que deseja cadastrar: ")
    categoria = input(f"Digite o nome da categoria do restaurante {nome_restaurante}:")
    dados_do_restaurante = {
        "nome": nome_restaurante,
        "categoria": categoria,
        "avaliações": [],
        "ativo": False,
    }
    restaurantes.append(dados_do_restaurante)
    print(f"restaurante {nome_restaurante} foi cadastrado com sucesso!\n")
    voltar_ao_menu_principal()


def calcular_media_restaurante(avaliações):

    if avaliações:
        media = sum(avaliações) / len(avaliações)
        return media
    else:
        return "Sem avaliações"


def listar_restaurantes():
    """essa função lista os restaurantes"""
    os.system("cls")
    exibir_subtitulo("Lista de restaurantes")

    print(
        f"{'Nome do restaurante'.ljust(21)}| {'Categoria'.ljust(20)} | {'Status'.ljust(20)} | {'Classificação e avaliações'.ljust(20)}"
    )
    print()

    for restaurante in restaurantes:
        nome_restaurante = restaurante["nome"]
        categoria = restaurante["categoria"]
        ativo = "Ativado" if restaurante["ativo"] else "Desativado"

        media = calcular_media_restaurante(restaurante["avaliações"])

        print(
            f"{nome_restaurante.ljust(20)} | {categoria.ljust(20)} | {ativo.ljust(20)} | {str(media).ljust(20)}"
        )
    voltar_ao_menu_principal()


def alternar_estado_do_restaurante():
    """Essa função altera o estado do restaurante

    input:
    - nome do restaurante que deseja mudar o estado

    outputs:
    - Se o restaurante Digitado estiver na lista do dicionárioo estado dele muda
    - Se o restaurante digitado não estiver na lista do dicionário, exíbi que ele não foi encontrado

    """
    exibir_subtitulo("Alternando estado do restaurante")
    nome_restaurante = input(
        "Digite o nome do restaurante que deseja alterar o estado: "
    )
    restaurante_encontrado = False

    for restaurante in restaurantes:
        if nome_restaurante == restaurante["nome"]:
            restaurante_encontrado = True
            restaurante["ativo"] = not restaurante["ativo"]
            mensagem = (
                f"O restaurante {nome_restaurante} foi ativado com sucesso"
                if restaurante["ativo"]
                else f"O restaurante {nome_restaurante} foi desativado com sucesso"
            )
            print(mensagem)
    if not restaurante_encontrado:
        print("O restaurante não foi encontrado")

    voltar_ao_menu_principal()


def opcao_invalida():
    """Essa função será exibida caso o usuário digite uma tecla fora das opções"""
    print("Opção inválida!\n")
    voltar_ao_menu_principal()


def voltar_ao_menu_principal():
    voltar_menu = input("\nPressione 1 para voltar ao menu inicial: ")

    if voltar_menu == "1":
        main()
    else:
        opcao_invalida()


def main():
    """Função principal que inicia o programa"""
    os.system("cls")
    exibir_nome_do_programa()
    exibir_opcoes()
    escolher_opcao()


if __name__ == "__main__":
    main()
