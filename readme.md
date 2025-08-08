# Projeto Pesquisa Linear em Python

Este projeto implementa um algoritmo simples de **Pesquisa Linear** em Python, que busca um valor dentro de uma lista e retorna a posição da primeira ocorrência, ou indica que o valor não foi encontrado.

---

## Como funciona

A pesquisa linear percorre sequencialmente cada elemento da lista até encontrar o valor buscado. Se encontrado, retorna o índice; caso contrário, retorna `-1`.

---

## Arquivos do projeto

- `pesquisa.py`: Contém a implementação da função `pesquisa_linear` e a interface simples para entrada e saída no terminal.
- `test_pesquisa.py`: Contém testes automatizados para validar a função utilizando a biblioteca padrão `unittest` do Python.

---

## Como usar

1. Clone o repositório ou faça o download dos arquivos.
2. Execute o programa principal:

```bash
python pesquisa.py
Insira a lista de números separados por vírgula (exemplo: 10, 20, 30, 40).
```


* Digite o valor que deseja buscar.

- Veja o resultado da busca exibido no terminal.

- Como testar
* Para rodar os testes automatizados, execute:

```bash

python test_pesquisa.py
```


* Os testes são feitos usando a biblioteca padrão unittest do Python, que não requer instalação adicional. Eles validam os seguintes casos:

- Valor presente na lista.

- Valor ausente na lista.

- Lista vazia.

- Lista com múltiplas ocorrências do valor buscado (retorna a primeira).

Exemplo de uso

```plaintext

Pesquisa Linear em Python

Digite uma lista de números separados por vírgula: 5, 8, 3, 7, 9
Digite o valor que deseja buscar na lista: 7
Valor 7 encontrado na posição 3.
```

# Contribuição
* Contribuições são bem-vindas! Sinta-se à vontade para abrir issues ou pull requests.

# Licença
- Este projeto está sob a licença MIT.

