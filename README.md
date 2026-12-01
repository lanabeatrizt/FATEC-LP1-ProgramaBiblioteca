# 📚 Sistema de Gerenciamento de Biblioteca (`biblioteca.py`)

Aplicação em linha de comando (CLI) desenvolvida em **Python** para a disciplina de **Linguagem de Programação 1 (ADS - FATEC)**. O sistema gerencia um acervo de livros com carregamento inicial e persistência de dados em arquivo CSV.

---

## ⚙️ Funcionalidades

O programa opera por meio de um menu interativo no terminal (opções de `0` a `5`):

1. **Listar acervo:** Exibe todos os livros cadastrados com suas respectivas informações.
2. **Cadastrar livro:** Adiciona um novo título ao acervo em memória e persiste o registro automaticamente no arquivo `livros.csv`.
3. **Buscar por autor:** Filtra e exibe os livros correspondentes ao autor informado.
4. **Buscar por gênero:** Localiza títulos pertencentes a um gênero específico.
5. **Listar gêneros:** Apresenta todos os gêneros únicos disponíveis no acervo, sem repetições.
0. **Sair:** Encerra a execução do programa.

---

## 🧠 Conceitos e Estruturas Aplicadas

- **Estruturas de Dados:** Uso de dicionários (`dict`) para organização do acervo, conjuntos (`set`) para armazenamento de gêneros sem duplicidade e tipagem adequada (`int` para ano e quantidade).
- **Persistência em Arquivo:** Leitura e escrita (`append`) no arquivo `livros.csv` com codificação `utf-8`, utilizando `;` como delimitador de colunas e `|` para múltiplos gêneros.
- **Modularização:** Separação da lógica em funções específicas (`listar`, `cadastrar`, `buscar_por_autor`, `buscar_por_genero` e `listar_generos`), mantendo a responsabilidade de entrada/saída isolada quando necessário.
- **Tratamento de Exceções:** Uso de blocos `try/except` para lidar com possíveis falhas na abertura ou leitura do arquivo de dados.

---

## 📄 Formato do `livros.csv`

O arquivo de dados deve estar no mesmo diretório do script, seguindo o padrão abaixo:

```csv
Título;Autor;Ano;Quantidade;Gêneros
Dom Casmurro;Machado de Assis;1899;3;Romance|Clássico
1984;George Orwell;1949;5;Ficção Científica|Distopia
