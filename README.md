# Gerenciador de Backlog de Jogos

Aplicação de linha de comando em Python para organizar sua lista de jogos a zerar, com operações completas de CRUD e persistência em arquivo JSON.

## Funcionalidades

- **Adicionar** jogos com título, plataforma, gênero, status e nota pessoal (0 a 10)
- **Listar** todos os jogos cadastrados
- **Filtrar** por status: `quero jogar`, `jogando` ou `zerado`
- **Atualizar** status e nota de um jogo existente
- **Remover** jogos da lista
- **Estatísticas**: total de jogos, distribuição por status e nota média
- **Persistência automática**: os dados são salvos em `jogos.json` a cada alteração e recarregados ao iniciar

## Como executar

Requer **Python 3.10** ou superior. Nenhuma dependência externa.

```bash
git clone https://github.com/felipeminusso-dev/ListaDeJogosParaZerar.git
cd ListaDeJogosParaZerar
python ListaDeJogosParaZerar.py
```

## Exemplo de uso

```
=== GERENCIADOR DE BACKLOG DE JOGOS ===
1. Adicionar jogo
2. Listar jogos
3. Filtrar por status
4. Atualizar jogo
5. Remover jogo
6. Estatísticas
7. Sair
Escolha uma opção: 1

Título: Elden Ring
Plataforma (PC, PS5, Xbox, Switch...): PS5
Gênero: RPG
Status (quero jogar / jogando / zerado): jogando
Nota pessoal (0 a 10, Enter para pular): 10
✓ 'Elden Ring' adicionado com sucesso!
```

## Estrutura de dados

Cada jogo é armazenado como um objeto JSON:

```json
{
  "titulo": "Elden Ring",
  "plataforma": "PS5",
  "genero": "RPG",
  "status": "jogando",
  "nota": 10.0
}
```

## Tecnologias

- Python 3
- JSON para persistência

---

Projeto de estudo focado em estruturas de dados, manipulação de arquivos e operações CRUD.
