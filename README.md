# Sistema de Cadastro de Alunos em Python

Sistema modular em linha de comando (CLI) desenvolvido em Python para gerenciamento de matrículas escolares, utilizando manipulação de arquivos de texto (`.txt`) para persistência de dados sem necessidade de banco de dados externo.

## Funcionalidades

- **Cadastro com Matrícula Única:** Coleta os dados do aluno, verifica os registros existentes no arquivo e gera automaticamente o próximo número de matrícula disponível ao finalizar o preenchimento, impedindo duplicidades.
- **Padronização de Dados:** Tratamento automático das entradas de texto (remoção de espaços extras, capitalização de nomes e extração do ano de nascimento).
- **Listagem Geral:** Exibição de todos os alunos cadastrados no documento.
- **Consulta Individual:** Busca rápida de registros específicos por número de matrícula ou nome.
- **Atualização de Registros:** Edição de nome e ano de nascimento mantendo o número de matrícula original intacto.
- **Exclusão de Registros:** Remoção segura de alunos a partir da matrícula informada.

## Estrutura do Projeto

```text
├── main.py              # Menu interativo e controle de fluxo principal
├── funcoes.py           # Módulo com as operações de arquivo e CRUD (opcional, caso separado)
└── documentação.txt     # Base de dados persistente gerada automaticamente em UTF-8
