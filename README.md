# Transc Audio — Sistema do Zero

## Propósito do projeto

Este projeto é uma base didática para ensinar alunos a utilizar diferentes tecnologias na programação de aplicativos. A proposta é construir um sistema pequeno, entender como suas partes se comunicam e, depois que a base estiver funcional, evoluí-lo em etapas.

O exemplo escolhido é um aplicativo web que recebe um áudio, gera uma transcrição em português com o Whisper e guarda o arquivo junto com o texto no PostgreSQL. O foco inicial é compreender o fluxo completo de dados, da interface até a persistência.

## Escopo mínimo testável

A primeira versão deve permitir:

1. Abrir uma página com um formulário para selecionar um arquivo de áudio.
2. Enviar o arquivo ao servidor.
3. Transcrever o áudio em português usando o Whisper executado localmente.
4. Salvar o arquivo e a transcrição na mesma linha do PostgreSQL.
5. Exibir a transcrição na página.

O escopo pode ser considerado funcional quando um áudio válido é enviado, transcrito, armazenado e apresentado ao usuário. Também se deve verificar que um envio sem arquivo não é tratado como uma transcrição bem-sucedida.

## Tecnologias e responsabilidades

### Frontend

- **HTML** define a página e o formulário de envio.
- **Jinja**, integrado ao Flask, insere a transcrição retornada pelo servidor na página.

O Frontend coleta o arquivo e apresenta o resultado. A transcrição e o acesso ao banco ficam no Backend.

### Backend

- **Python** implementa o fluxo do aplicativo.
- **Flask** recebe o envio do formulário e devolve a página com o resultado.
- **OpenAI Whisper** transcreve o arquivo localmente, com o idioma configurado como português.
- **Psycopg 3** conecta o aplicativo ao PostgreSQL e grava os dados.

### Banco de dados

- **PostgreSQL** armazena os dados da aplicação.
- A tabela `transcriptions` guarda o nome do arquivo, o áudio em `BYTEA`, a transcrição em `TEXT` e os dados de identificação e data de criação.

## Construção por etapas

O desenvolvimento começa com o menor fluxo completo: formulário, rota, transcrição e gravação. Depois de validar essa base, novas funcionalidades podem ser implementadas em incrementos pequenos, mantendo cada etapa verificável.

Possíveis evoluções incluem listar transcrições anteriores, consultar uma transcrição, permitir excluir registros, melhorar as mensagens de erro, validar os formatos e tamanhos dos arquivos e separar configurações de ambiente do código.

## Estrutura atual

```text
src/transc_audio/
├── main.py                 # aplicação Flask e fluxo de transcrição
└── templates/
    └── index.html          # formulário e exibição do resultado
```

As dependências do projeto são declaradas em `pyproject.toml` e gerenciadas com `uv`.
