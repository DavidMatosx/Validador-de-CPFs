📄 Validador de CPF em Python

Este é um projeto simples que permite verificar se um número de CPF (Cadastro de Pessoa Física) brasileiro é válido ou inválido, usando regras oficiais da Receita Federal desenvolvido por mim.

🧪 Não faz consulta a bancos de dados — a validação é matemática, baseada nos dígitos verificadores.

✅ Funcionalidades

Verifica se um CPF é estruturalmente válido

Ignora pontuações (como pontos e traços)

Detecta CPFs com todos os dígitos iguais (ex: 111.111.111-11)

Pronto para uso em linha de comando

🧠 Como funciona

A validação de CPF segue 3 etapas:

Limpeza: remove pontos e traços

Verificação de repetição: rejeita CPFs como 00000000000, 11111111111, etc.

Cálculo dos dígitos verificadores (penúltimo e último dígito), com base nos 9 primeiros dígitos
