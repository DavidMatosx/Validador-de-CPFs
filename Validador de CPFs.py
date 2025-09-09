# Códigos ANSI para cores
ROXO = '\033[95m'
VERDE = '\033[92m'
VERMELHO = '\033[91m'
RESET = '\033[0m'

# Dicionário com todas as mensagens traduzidas
MESSAGES = {
    'pt': {
        'title': 'Desenvolvido por David Matos',
        'welcome': 'Bem-vindo ao validador de CPF!',
        'instructions': "Digite um CPF para validar ou 'sair' para encerrar.",
        'prompt': "Digite o CPF: ",
        'valid': "O CPF '{}' é VÁLIDO.",
        'invalid': "O CPF '{}' é INVÁLIDO.",
        'exit_message': "Programa encerrado.",
        'exit_prompt': "Pressione Enter para fechar..."
    },
    'en': {
        'title': 'Developed by David Matos',
        'welcome': 'Welcome to the CPF validator!',
        'instructions': "Enter a CPF to validate or 'exit' to quit.",
        'prompt': "Enter a CPF: ",
        'valid': "The CPF '{}' is VALID.",
        'invalid': "The CPF '{}' is INVALID.",
        'exit_message': "Program finished.",
        'exit_prompt': "Press Enter to close..."
    }
}

def validar_cpf(cpf):
    """
    Valida um número de CPF.
    Retorna True se o CPF for válido, False caso contrário.
    """
    cpf = ''.join(filter(str.isdigit, cpf))
    if len(cpf) != 11 or cpf == cpf[0] * 11:
        return False
    soma_1 = sum(int(cpf[i]) * (10 - i) for i in range(9))
    digito_1 = 11 - (soma_1 % 11)
    if digito_1 > 9:
        digito_1 = 0
    if int(cpf[9]) != digito_1:
        return False
    soma_2 = sum(int(cpf[i]) * (11 - i) for i in range(10))
    digito_2 = 11 - (soma_2 % 11)
    if digito_2 > 9:
        digito_2 = 0
    return int(cpf[10]) == digito_2

# --- Seleção de idioma ---
while True:
    lang = input("Select language (PT/EN): ").lower()
    if lang in MESSAGES:
        break
    print("Language not supported. Please choose 'PT' or 'EN'.")

# --- Lógica principal do validador ---
print(f"\n{ROXO}{MESSAGES[lang]['title']}{RESET}")
print("-" * 30)
print(MESSAGES[lang]['welcome'])
print(MESSAGES[lang]['instructions'])
print("-" * 30)

while True:
    cpf_digitado = input(MESSAGES[lang]['prompt'])

    if cpf_digitado.lower() in ['sair', 'exit']:
        print(f"\n{MESSAGES[lang]['exit_message']}")
        break

    if validar_cpf(cpf_digitado):
        print(f"{VERDE}{MESSAGES[lang]['valid'].format(cpf_digitado)}{RESET}")
    else:
        print(f"{VERMELHO}{MESSAGES[lang]['invalid'].format(cpf_digitado)}{RESET}")
    
    print("-" * 30)

input(MESSAGES[lang]['exit_prompt'])