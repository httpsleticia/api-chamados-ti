# Service Desk — API de Chamados de TI

Este projeto é uma aplicação web completa para gerenciamento de chamados de suporte técnico (Help Desk), desenvolvida em **Django** como trabalho final da disciplina de Programação para Internet.

A proposta principal foi construir uma API REST do zero utilizando apenas recursos nativos do Django (como `JsonResponse` e manipulação direta de métodos HTTP, sem o uso de bibliotecas externas como o Django REST Framework), acompanhada de uma interface web que consome todas as rotas de forma assíncrona com JavaScript (`fetch`), sem recarregar a página.

---

## O que o sistema faz

* **Fila de chamados organizada:** lista os tickets priorizando os chamados em aberto e ordenando do nível de urgência mais alto para o mais baixo.
* **Abertura de novos chamados:** permite registrar problemas informando título, solicitante/setor e prioridade, com validação de campos obrigatórios e exibição das mensagens de erro diretamente na tela.
* **Atualização de status em tempo real:** possibilita marcar um chamado como resolvido ou reabri-lo com um clique, enviando requisições `PUT` para a API.
* **Exclusão segura:** remove registros do banco de dados mediante confirmação do usuário via `DELETE`.
* **Painel administrativo:** oferece gestão completa dos registros pelo Django Admin.

---

## Tecnologias utilizadas

* **Python 3** e **Django** (back-end, ORM, views de API e servidor de templates)
* **SQLite** (banco de dados relacional)
* **HTML5, CSS3 e JavaScript puro (`fetch` API)** (interface web)

---

## Estrutura de dados (`Chamado`)

Cada chamado armazenado no banco de dados e trafegado em JSON pela API segue o formato abaixo:

| Campo | Tipo | Descrição |
| --- | --- | --- |
| `id` | Inteiro | Identificador único gerado automaticamente |
| `titulo` | Texto (`CharField`) | Resumo do problema ou solicitação |
| `solicitante` | Texto (`CharField`) | Nome do colaborador e/ou setor responsável |
| `prioridade` | Inteiro (`IntegerField`) | Nível de urgência: `1` (Baixa), `2` (Média) ou `3` (Alta) |
| `resolvido` | Booleano (`BooleanField`) | Indica se o atendimento foi concluído (`false` por padrão) |

---

## Como rodar o projeto localmente

Certifique-se de ter o **Python** instalado na máquina. Em seguida, abra o terminal na pasta raiz do projeto e execute os passos abaixo:

1. **Crie o ambiente virtual:**
   ```bash
   python -m venv venv
   ```

2. **Ative o ambiente virtual:**
   * **Windows (CMD ou PowerShell):**
     ```bash
     venv\Scripts\activate
     ```
   * **Linux / macOS:**
     ```bash
     source venv/bin/activate
     ```

3. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Aplique as migrações do banco de dados:**
   ```bash
   python manage.py migrate
   ```

5. **Inicie o servidor local:**
   ```bash
   python manage.py runserver
   ```

Com o servidor rodando, basta abrir no navegador:
* **Interface do Service Desk:** `http://127.0.0.1:8000/`
* **Painel Administrativo:** `http://127.0.0.1:8000/admin/`
* **Endpoint principal da API:** `http://127.0.0.1:8000/api/chamados/`

---

## Banco de dados e acesso ao Admin

Para facilitar os testes e a avaliação, este repositório já inclui o arquivo **`db.sqlite3`** populado com chamados de exemplo e com o usuário administrador configurado:

* **Usuário:** `admin`
* **Senha:** `adm123`

---

## Rotas da API

Todas as respostas da API são retornadas em formato JSON (`application/json`), com exceção da rota `DELETE`, que retorna status `204 No Content`. Requisições com dados inválidos ou campos obrigatórios vazios retornam `400`, e buscas ou alterações em IDs inexistentes retornam `404`.

| Método | URL | Descrição | Respostas |
| --- | --- | --- | --- |
| `GET` | `/api/chamados/` | Lista todos os chamados | `200` |
| `POST` | `/api/chamados/` | Cadastra um chamado | `201`, `400` |
| `GET` | `/api/chamados/<id>/` | Busca um chamado pelo id | `200`, `404` |
| `PUT` | `/api/chamados/<id>/` | Altera um chamado | `200`, `400`, `404` |
| `DELETE` | `/api/chamados/<id>/` | Exclui um chamado | `204`, `404` |

### Exemplos de uso

**Corpo esperado no `POST /api/chamados/`:**
```json
{
  "titulo": "Erro ao conectar na impressora do setor",
  "solicitante": "Ana Paula (Financeiro)",
  "prioridade": 2
}
```

**Corpo aceito no `PUT /api/chamados/<id>/`** (permite enviar apenas os campos que deseja alterar):
```json
{
  "resolvido": true
}
```

---

## Contexto acadêmico

Projeto individual desenvolvido para a disciplina de **Programação para Internet** — Universidade Estadual do Norte do Paraná (UENP), Campus Luiz Meneghel.