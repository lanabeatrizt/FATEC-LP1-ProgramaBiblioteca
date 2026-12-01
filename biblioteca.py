# Programa desenvolvido por Lana Beatriz Thomé - LP1 - Biblioteca da Faculdade

# montando a tupla, já convertendo em int o ano e a quantidade, e em conjunto os gêneros, e no final montando o acervo que é um dicionário onde cada livro é um dicionário
acervo = {}

try:
    with open('livros.csv', 'r', encoding='utf-8') as arquivo:
        linhas_csv = arquivo.read().splitlines()
    for linha in linhas_csv:
        linha_limpa = linha.strip()
        if linha_limpa == "":
            continue
        partes = linha_limpa.split(";")
        if len(partes) != 6:
            continue
        codigo = partes[0].strip()
        titulo = partes[1].strip()
        autor = partes[2].strip()
        ano_texto = partes[3].strip()
        generos_texto = partes[4].strip()
        quantidade_texto = partes[5].strip()

        try:
            ano_num = int(ano_texto)
            quantidade_num = int(quantidade_texto)
        except ValueError:
            print(f'Número inválido no livro {codigo}, linha ignorada.')
            continue

        generos_set = set()
        for genero in generos_texto.split("|"):
            genero_limpo = genero.strip()
            if genero_limpo != "":
                generos_set.add(genero_limpo)

        tupla_livro = (
            codigo,
            titulo,
            autor,
            ano_num,
            generos_set,
            quantidade_num,
        )

        acervo[tupla_livro[0]] = {
            "titulo": tupla_livro[1],
            "autor": tupla_livro[2],
            "ano": tupla_livro[3],
            "generos": tupla_livro[4],
            "quantidade": tupla_livro[5],
        }
        
except FileNotFoundError:
    print('Arquivo livros.csv não encontrado.')
# print(acervo)

# funções do menu, criei uma pra cada item dele
# item 1
def listar(acervo):
    listalivros = []
    for codigo, dados_livro in acervo.items():
        generos_formatados = ", ".join(dados_livro["generos"])
        listalivros.append(f'Livro Cód.: {codigo} - {dados_livro["titulo"]} ({dados_livro["ano"]}) ({generos_formatados}), de {dados_livro["autor"]} ({dados_livro["quantidade"]} livros)')
    return listalivros

# item 2
def cadastrar(acervo, codigo, titulo, autor, ano_txt, generos_txt, qtde_txt, caminho_csv="livros.csv"):
    if codigo == "":
        return "Código não pode ficar vazio."
    if codigo in acervo:
        return f"Já existe um livro com o código {codigo}."

    try:
        ano_num = int(ano_txt)
        qtde_num = int(qtde_txt)
    except ValueError:
        return "Ano e quantidade precisam ser números inteiros."

    generos_set = set()
    for genero in generos_txt.split("|"):
        genero_limpo = genero.strip()
        if genero_limpo != "":
            generos_set.add(genero_limpo)

    acervo[codigo] = {
        "titulo": titulo,
        "autor": autor,
        "ano": ano_num,
        "generos": generos_set,
        "quantidade": qtde_num,
    }

    generos_csv = "|".join(generos_set)

    with open(caminho_csv, "a", encoding="utf-8") as arquivo:
        arquivo.write(f"{codigo};{titulo};{autor};{ano_num};{generos_csv};{qtde_num}\n")

    return "Livro cadastrado com sucesso!"

# item 3
def buscar_por_autor(acervo, autor_procurado):
    termo = autor_procurado.strip().lower()
    encontrados = []
    if termo == "":
        return encontrados
    for codigo, dados_livro in acervo.items():
        if termo in dados_livro["autor"].lower():
            generos_formatados = ", ".join(dados_livro["generos"])
            encontrados.append(
                f'Livro Cód.: {codigo} - {dados_livro["titulo"]} ({dados_livro["ano"]}) '
                f'({generos_formatados}), de {dados_livro["autor"]} ({dados_livro["quantidade"]} livros)'
            )

    return encontrados

# item 4
def buscar_por_genero(acervo, genero_procurado):
    termo = genero_procurado.strip().lower()
    encontrados = []
    if termo == "":
        return encontrados
    for codigo, dados_livro in acervo.items():
        for genero in dados_livro["generos"]:
            if termo in genero.lower():
                generos_formatados = ", ".join(dados_livro["generos"])
                encontrados.append(
                    f'Livro Cód.: {codigo} - {dados_livro["titulo"]} ({dados_livro["ano"]}) '
                    f'({generos_formatados}), de {dados_livro["autor"]} ({dados_livro["quantidade"]} livros)'
                )
                break

    return encontrados

# item 5
def listar_generos(acervo):
    generos_unicos = set()
    for dados_livro in acervo.values():
        for genero in dados_livro["generos"]:
            generos_unicos.add(genero)
    return sorted(generos_unicos)

# menu
while True:
    menu = input('''Menu da Biblioteca:
    1 - Listar Livros
    2 - Cadastrar livro
    3 - Buscar por autor
    4 - Buscar por gênero
    5 - Todos os gêneros
    0 - Sair
    Digite o número da opção desejada: ''').strip()
    if menu not in ["0", "1", "2", "3", "4", "5"]:
        print('Opção inválida, por favor digite uma opção de 0 a 5: ')
    elif menu == "1":
        resultado_lista = listar(acervo)
        print("Lista de Livros:")
        for item in resultado_lista:
            print(item)
    elif menu == "2":
        cadcodigo = input('Informe o Código do livro: ').strip()
        cadtitulo = input('Informe o Título do livro: ').strip()
        cadautor = input('Informe o Autor do livro: ').strip()
        cadano = input('Informe o Ano do livro com 4 dígitos: ').strip()
        cadgeneros = input('Informe o(s) Gênero(s) do livro, separados por |: ').strip()
        cadqtde = input('Informe a Quantidade de livros: ').strip()
        mensagem = cadastrar(acervo, cadcodigo, cadtitulo, cadautor, cadano, cadgeneros, cadqtde)
        print(mensagem)
    elif menu == "3":
        busca_autor = input('Digite o nome do autor: ').strip()
        resultados = buscar_por_autor(acervo, busca_autor)
        if len(resultados) == 0:
            print('Nenhum livro encontrado desse autor.')
        else:
            for item in resultados:
                print(item)
    elif menu == "4":
        busca_genero = input('Digite o gênero: ').strip()
        resultados = buscar_por_genero(acervo, busca_genero)
        if len(resultados) == 0:
            print('Nenhum livro encontrado para esse gênero.')
        else:
            for item in resultados:
                print(item)
    elif menu == "5":
        lista_generos = listar_generos(acervo)
        if len(lista_generos) == 0:
            print('Nenhum gênero cadastrado.')
        else:
            print('Gêneros cadastrados:')
            for genero in lista_generos:
                print(f'- {genero}')
    elif menu == "0":
        break