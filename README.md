










# FEBEU Chatbot

### Chatbot institucional com Retrieval-Augmented Generation (RAG)

**Desenvolvido por Eugênio Quintas**

---

## 1. Sobre o projecto

O FEBEU Chatbot é um assistente virtual desenvolvido para responder a perguntas sobre a FEBEU, uma startup tecnológica angolana fundada por Leonel Félix, Benvindo Alberto e Eugênio Quintas.

O principal objectivo é disponibilizar uma forma simples e rápida de consultar informações institucionais da empresa, permitindo que visitantes do website conheçam melhor a sua identidade, serviços, equipa, valores e áreas de actuação.

Durante o desenvolvimento, procurei construir uma solução que não dependesse exclusivamente da capacidade de um modelo de linguagem para produzir respostas. Em vez disso, implementei uma arquitectura baseada em **Retrieval-Augmented Generation (RAG)**, na qual as respostas são construídas a partir de informação previamente organizada e armazenada numa base de conhecimento.

Uma das principais preocupações foi garantir que o chatbot respondesse com base nas informações disponíveis, evitando inventar dados ou apresentar informações que não fazem parte da documentação institucional.

## 2. Objectivos

- Desenvolver um chatbot capaz de compreender perguntas em linguagem natural.
- Permitir a consulta de informações institucionais da FEBEU.
- Implementar um sistema RAG para melhorar a fundamentação das respostas.
- Organizar e armazenar conhecimento através de embeddings e pesquisa por similaridade.
- Integrar um modelo de linguagem para gerar respostas contextualizadas.
- Disponibilizar uma API para futura integração com o website da empresa.

## 3. Tecnologias e ferramentas

| Tecnologia | Aplicação no projecto |
|---|---|
| Python | Linguagem principal do backend. |
| FastAPI | Desenvolvimento da API e dos endpoints. |
| ChromaDB | Armazenamento de chunks e pesquisa vectorial. |
| Sentence Transformers | Geração de embeddings para documentos e perguntas. |
| all-MiniLM-L6-v2 | Modelo utilizado para gerar embeddings de 384 dimensões. |
| Google Gemini | Geração de respostas a partir do contexto recuperado. |
| google-genai | Biblioteca de integração com a API do Gemini. |
| PostgreSQL | Base de dados relacional preparada para funcionalidades futuras. |
| Docker | Containerização dos serviços. |
| Docker Compose | Orquestração do ambiente de desenvolvimento. |
| Markdown | Organização da documentação institucional e base de conhecimento. |

## 4. Arquitectura geral

O projecto utiliza uma arquitectura RAG composta por duas fases principais: preparação do conhecimento e geração de respostas.

### 4.1. Preparação da base de conhecimento

Antes de o chatbot responder às perguntas, é necessário preparar a informação institucional.

O processo segue estas etapas:

1. Leitura do documento institucional.
2. Identificação e organização das secções.
3. Divisão do conteúdo em unidades de informação.
4. Agrupamento das unidades em chunks.
5. Geração de embeddings.
6. Armazenamento dos dados no ChromaDB.

### 4.2. Processamento de uma pergunta

Quando um utilizador envia uma pergunta, acontece o seguinte:

1. A API recebe a pergunta.
2. O sistema transforma a pergunta num embedding.
3. O ChromaDB procura os chunks mais próximos semanticamente.
4. Os conteúdos recuperados são enviados como contexto ao Gemini.
5. O modelo utiliza esse contexto para formular uma resposta.
6. A API devolve a resposta ao utilizador.

### Fluxo simplificado

```text
              DOCUMENTO INSTITUCIONAL
                        |
                        v
                  Markdown Parser
                        |
                        v
                     Chunking
                        |
                        v
              Sentence Transformers
                        |
                        v
                   Embeddings
                        |
                        v
                     ChromaDB
                        |
                        |
                        v
UTILIZADOR ---> PERGUNTA ---> FASTAPI
                                 |
                                 v
                         Query Embedding
                                 |
                                 v
                           CHROMADB
                                 |
                                 v
                         Chunks recuperados
                                 |
                                 v
                           GOOGLE GEMINI
                                 |
                                 v
                         RESPOSTA FINAL
```

## 5. Etapas de desenvolvimento

### 5.1. Organização da base de conhecimento

Comecei pela construção de um documento institucional em Markdown.

O ficheiro `FEBEU_ENTERPRISE.md` reúne informações sobre a identidade da empresa, história, missão, visão, valores, equipa, serviços, estrutura organizacional e outros aspectos institucionais.

Escolhi Markdown porque permite organizar o conteúdo através de títulos, subtítulos, parágrafos e listas, facilitando a interpretação e o processamento posterior.

A organização do documento foi particularmente importante porque a qualidade da informação recuperada depende também da forma como o conhecimento está estruturado.

### 5.2. Parsing do documento

Depois de organizar a documentação, desenvolvi um parser responsável por identificar a estrutura do Markdown.

O objectivo foi separar o documento em secções e preservar a relação entre títulos principais e subtítulos.

Por exemplo:

```markdown
## Estrutura Organizacional

### Eugênio Quintas

Responsável pelas áreas de:
- Automação;
- Desenvolvimento de Chatbots;
- Inteligência Artificial.
```

O parser permite identificar a secção principal e os respectivos subtítulos, mantendo a hierarquia da informação.

Esta etapa facilita a preparação do conteúdo para o chunking.

### 5.3. Chunking

Esta foi uma das etapas que exigiu maior atenção durante o desenvolvimento.

O chunking consiste em dividir documentos extensos em unidades menores de informação, chamadas chunks.

A principal dificuldade não estava simplesmente em dividir o texto, mas em garantir que cada chunk preservasse o seu significado.

Inicialmente, trabalhei com uma divisão baseada na quantidade de tokens. Durante os testes, percebi que essa abordagem podia separar informações relacionadas, como o nome de um fundador e as respectivas responsabilidades.

Para resolver esse problema, desenvolvi uma abordagem que considera a estrutura do conteúdo.

O processo passou a considerar:

- Identificação de parágrafos.
- Preservação de itens de listas.
- Agrupamento de unidades completas.
- Contagem de tokens.
- Inclusão do título da secção no conteúdo dos chunks.

A contagem de tokens é feita através de um tokenizer, permitindo controlar aproximadamente o tamanho dos chunks.

O objectivo é evitar que a divisão do documento destrua relações importantes entre as informações.

### 5.4. Geração de embeddings

Depois da criação dos chunks, implementei a geração de embeddings utilizando a biblioteca Sentence Transformers.

Utilizei o modelo:

`sentence-transformers/all-MiniLM-L6-v2`

Este modelo transforma textos em representações vectoriais com 384 dimensões.

Os embeddings permitem representar semanticamente os conteúdos, tornando possível procurar informações com base no significado das perguntas, e não apenas na correspondência exacta de palavras.

Também implementei a geração de embeddings para as perguntas dos utilizadores, utilizando o mesmo modelo aplicado aos documentos.

### 5.5. Armazenamento e pesquisa vectorial

Para armazenar os chunks e os respectivos embeddings, utilizei o ChromaDB.

Cada registo contém:

- Um identificador único.
- O conteúdo textual.
- O embedding correspondente.
- Metadados sobre a origem e a secção do documento.

Configurei a colecção para utilizar a métrica de distância Cosine.

Esta configuração permite comparar a proximidade semântica entre a pergunta e os conteúdos armazenados.

Durante o desenvolvimento, utilizei operações como:

- `get_or_create_collection()`
- `upsert()`
- `query()`
- `get()`
- `count()`

Também realizei testes para verificar os documentos armazenados, as distâncias devolvidas e a correspondência entre os chunks gerados e os dados existentes na colecção.

### 5.6. Implementação do Retriever

O Retriever é responsável por procurar informação relevante na base de conhecimento.

Quando recebe uma pergunta:

1. Gera o embedding da pergunta.
2. Envia esse embedding ao ChromaDB.
3. Executa uma pesquisa por similaridade.
4. Recupera os chunks mais próximos.
5. Devolve os conteúdos que serão utilizados como contexto.

Esta componente é importante porque a qualidade da resposta depende, em grande medida, da qualidade da informação recuperada.

### 5.7. Integração com o Google Gemini

Depois de implementar a recuperação de informação, integrei o Google Gemini para a geração das respostas.

Utilizei a biblioteca `google-genai` para comunicar com a API do modelo.

O Gemini recebe:

- A pergunta original do utilizador.
- Os conteúdos recuperados pelo Retriever.
- Instruções que definem o comportamento do assistente.

Configurei o modelo para responder com base no contexto institucional fornecido, reconhecer quando não dispõe de informação suficiente e manter uma comunicação profissional e acessível.

A intenção é que o modelo funcione como uma camada de interpretação e geração de linguagem, enquanto a base de conhecimento fornece a informação que fundamenta as respostas.

### 5.8. Desenvolvimento da API com FastAPI

Utilizei FastAPI para disponibilizar as funcionalidades do chatbot através de uma API REST.

O principal endpoint implementado é:

`POST /ask`

Recebe uma pergunta e devolve a resposta gerada pelo sistema.

Exemplo de pedido:

```json
{
    "question": "Quais são os serviços da FEBEU?"
}
```

Exemplo de resposta:

```json
{
    "question": "Quais são os serviços da FEBEU?",
    "answer": "Resposta baseada na informação institucional...",
    "duration": 5.2
}
```

O valor de duração é ilustrativo.

Também utilizei a documentação automática disponibilizada pelo FastAPI para testar os endpoints através do Swagger UI.

A documentação pode ser consultada em:

`http://localhost:8000/docs`

### 5.9. Containerização com Docker

Utilizei Docker para organizar o ambiente de execução e reduzir a dependência da configuração directa da máquina.

Com Docker Compose, preparei os serviços necessários para o projecto:

- FastAPI: aplicação backend.
- ChromaDB: armazenamento e pesquisa vectorial.
- PostgreSQL: base de dados relacional preparada para funcionalidades futuras.

A utilização de containers permite manter os serviços isolados e facilita a reprodução do ambiente de desenvolvimento.

O PostgreSQL está integrado na infraestrutura, mas não é actualmente uma dependência do fluxo principal de RAG.

## 6. Estrutura do projecto

```text
Chatbot-Febeu/
│
├── compose.yml
├── Dockerfile
├── Design.md
├── README.md
│
├── febeu-chatbot/
│   └── app/
│       ├── api/
│       │   ├── chat.py
│       │   ├── health.py
│       │   └── get_connect.py
│       │
│       ├── database/
│       │   ├── chromaDb.py
│       │   └── database.py
│       │
│       ├── rag/
│       │   ├── retriever.py
│       │   ├── gen_embeddings.py
│       │   └── embedder.py
│       │
│       ├── llm/
│       │   └── provider.py
│       │
│       └── services/
│           ├── chunking.py
│           ├── markdown_parser.py
│           └── tokenizer.py
│
├── knowledge_base/
│   └── FEBEU_ENTERPRISE.md
│
├── pyproject.toml
│
└── secrets/
    └── postgres_password.txt
```

## 7. Configuração e execução

### Pré-requisitos

- Python.
- Docker.
- Docker Compose.
- Uma API Key do Google Gemini.

### Configuração das variáveis de ambiente

Cria um ficheiro `.env` com as variáveis necessárias à aplicação.

Exemplo:

```env
MODEL_IA_KEY=YOUR_GEMINI_API_KEY

POSTGRES_DB=febeu_chatbot
POSTGRES_USER=equintas
```

A password do PostgreSQL é gerida através de Docker Secrets.

**Importante:** não colocar API Keys, passwords ou outros dados sensíveis no repositório.

### Iniciar os serviços

Na raiz do projecto:

```bash
sudo docker compose up --build -d
```

Para consultar os serviços:

```bash
sudo docker compose ps
```

Para consultar os logs:

```bash
sudo docker compose logs -f
```

### Testar a API

Depois de iniciar a aplicação, acede à documentação interactiva:

```text
http://localhost:8000/docs
```

Utiliza o endpoint `POST /ask` para enviar perguntas ao chatbot.

## 8. Desafios encontrados

Durante o desenvolvimento, alguns problemas exigiram investigação e testes adicionais.

**Preservação do contexto durante o chunking**

Percebi que dividir texto apenas pela quantidade de tokens podia separar informações que deveriam permanecer relacionadas. Trabalhei numa estratégia que respeita unidades de conteúdo e preserva os títulos das secções.

**Qualidade da recuperação semântica**

Nem sempre a pergunta mais simples recuperava a informação esperada. Comparei resultados, distâncias e diferentes formulações de perguntas para compreender o comportamento da pesquisa vectorial.

**Gestão de embeddings**

Foi necessário garantir que documentos e perguntas utilizassem o mesmo modelo de embeddings e a mesma dimensão vectorial.

**Integração dos diferentes serviços**

A comunicação entre FastAPI, ChromaDB, PostgreSQL e Gemini exigiu uma organização clara das responsabilidades de cada componente.

Estes desafios ajudaram-me a compreender que construir um sistema RAG não significa simplesmente ligar uma base de dados vectorial a um modelo de linguagem. É necessário cuidar da preparação do conhecimento, da recuperação e da geração das respostas.

## 9. Segurança e próximos passos

O projecto encontra-se em desenvolvimento e ainda existem aspectos a validar antes da disponibilização pública.

As próximas melhorias incluem:

- Implementar mecanismos para impedir a exposição de contactos pessoais.
- Reforçar a validação das perguntas recebidas pela API.
- Melhorar o tratamento de erros e indisponibilidade dos serviços externos.
- Avaliar a qualidade das respostas através de um conjunto de perguntas de teste.
- Testar o comportamento com vários pedidos simultâneos.
- Preparar a aplicação para execução num servidor de produção.
- Integrar o chatbot no website institucional da FEBEU.
- Implementar um mecanismo de encaminhamento de perguntas sem resposta para a equipa.

## 10. O que aprendi com este projecto

Este projecto permitiu-me trabalhar com conceitos que vão além da implementação de endpoints ou da integração de bibliotecas.

Tive a oportunidade de compreender melhor:

- Como funciona uma arquitectura RAG.
- Como documentos podem ser preparados para pesquisa semântica.
- Como funcionam embeddings e pesquisa vectorial.
- Como a estratégia de chunking influencia a recuperação de informação.
- Como integrar modelos de linguagem em aplicações backend.
- Como organizar serviços utilizando Docker Compose.
- Como testar e analisar os resultados de um sistema de recuperação.

Uma das principais aprendizagens foi perceber que a qualidade de um sistema baseado em IA não depende apenas do modelo utilizado. A organização dos dados, as decisões de arquitectura e a forma como os componentes comunicam têm um papel igualmente importante.

---

## 11. Autor

**Eugênio Quintas**

Software Developer | Backend Development | AI Engineering

GitHub: [@equintas27](https://github.com/equintas27)

---

*FEBEU! Porque o país precisa!*



















# Chatbot-Febeu
Implementar o chatbot da empresa Febeu
1. psycopg
O Psycopg é um driver que permite às aplicações Python comunicar com o PostgreSQL.

Com ele podemos:
- Estabelecer ligações à base de dados.
- Executar consultas SQL.
- Inserir, actualizar e eliminar registos.
- Recuperar resultados das consultas.
2. asyncpg
O asyncpg também permite comunicar com PostgreSQL, mas foi desenvolvido especificamente para trabalhar com operações assíncronas através de asyncio.
