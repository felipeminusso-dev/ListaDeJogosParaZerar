# Gerenciador de Backlog de Jogos

Projeto desenvolvido na disciplina de **Raciocínio Computacional** aplicando conceitos fundamentais de lógica de programação em Python.

O sistema permite gerenciar uma lista pessoal de jogos para zerar, com operações completas de CRUD e persistência de dados entre sessões.

---

## Funcionalidades

- Adição de um ou vários jogos de uma vez
- Listagem de todos os jogos cadastrados com gênero e histórico de edições
- Atualização de nome ou gênero com registro automático no histórico
- Remoção de jogos da lista
- Persistência via arquivo JSON — a lista é salva e restaurada entre sessões
- Validação de entradas e tratamento de erros

---

## Comandos

| Comando  | Descrição                              |
|----------|----------------------------------------|
| ADD      | Adiciona um ou mais jogos à lista      |
| LIST     | Exibe todos os jogos cadastrados       |
| UPDATE   | Edita o nome ou gênero de um jogo      |
| DELETE   | Remove um jogo da lista                |
| ABOUT    | Exibe informações sobre o programa     |
| QUIT     | Salva e encerra o programa             |

---

## Conceitos aplicados

- **Laços e condicionais**: controle do fluxo do menu principal
- **Listas e dicionários**: armazenamento estruturado dos dados
- **Funções**: separação das responsabilidades de leitura e escrita
- **Persistência em JSON**: dados salvos no arquivo `portfolio.json`
- **Tratamento de erros**: blocos `try/except` para entradas inválidas

---

## Como executar

1. Clone o repositório:
```bash
git clone https://github.com/felipeminusso-dev/gerenciador-backlog-jogos.git
```

2. Execute o script:
```bash
python AS2.py
```

---

## Tecnologias

- Python 3
- JSON (biblioteca padrão)

---

## Sobre

Projeto acadêmico do 1º semestre — disciplina de Raciocínio Computacional.
