# Transc Audio — Sistema do Zero

## Propósito do projeto

Este projeto é uma base didática para ensinar alunos a utilizar diferentes tecnologias na programação de aplicativos. A proposta é construir um sistema pequeno, entender como suas partes se comunicam e, depois que a base estiver funcional, evoluí-lo em etapas.

O exemplo escolhido é um aplicativo web que recebe um áudio, gera uma transcrição em português com o Whisper e guarda o arquivo junto com o texto no PostgreSQL. O foco inicial é compreender o fluxo completo de dados, da interface até a persistência.

## Escopo mínimo testável

O primeiro marco valida o fluxo principal sem banco de dados e sem recursos extras de interface. Ele deve permitir:

1. Abrir uma página feita com HTML puro, contendo um formulário para selecionar um arquivo de áudio.
2. Enviar o arquivo para o servidor Flask.
3. Transcrever o áudio em português usando o Whisper executado localmente.
4. Exibir a transcrição como resposta.

Neste marco, não há banco de dados, armazenamento permanente, JavaScript, CSS ou framework de Frontend. O escopo pode ser considerado funcional quando um áudio válido é enviado, transcrito e apresentado ao usuário.

## Tecnologias e responsabilidades

### Frontend

- **HTML puro** define a página e o formulário de envio na etapa inicial.

O Frontend coleta o arquivo e apresenta a resposta. A transcrição fica no Backend.

### Backend

- **Python** implementa o fluxo do aplicativo.
- **Flask** recebe o envio do formulário e devolve a página com o resultado.
- **OpenAI Whisper** transcreve o arquivo localmente, com o idioma configurado como português.

### Banco de dados

O banco de dados fica fora do escopo mínimo. Depois de validar o fluxo inicial, a persistência pode ser adicionada com **PostgreSQL** e **Psycopg 3**. Nessa etapa, a tabela `transcriptions` pode guardar o nome do arquivo, o áudio em `BYTEA` e a transcrição em `TEXT`.

## Construção por etapas

O desenvolvimento começa com o menor fluxo completo: formulário HTML, rota Flask, transcrição e resposta. Depois de validar essa base, a persistência no PostgreSQL pode ser a próxima etapa. Em seguida, novas funcionalidades podem ser implementadas em incrementos pequenos, mantendo cada etapa verificável.

Possíveis evoluções incluem listar transcrições anteriores, consultar uma transcrição, permitir excluir registros, melhorar as mensagens de erro, validar os formatos e tamanhos dos arquivos e separar configurações de ambiente do código.

## Estrutura atual

```text
src/transc_audio/
├── main.py                 # aplicação Flask e fluxo de transcrição
└── templates/
    └── index.html          # formulário e exibição do resultado
```

As dependências do projeto são declaradas em `pyproject.toml` e gerenciadas com `uv`.
