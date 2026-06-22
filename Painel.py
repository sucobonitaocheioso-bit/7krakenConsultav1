import os
import requests

os.system("clear")
RED = "\033[91m"
WHITE = "\033[97m"
RESET = "\033[0m"


REDD = "\033[31m"
RESETY = "\033[0m"

banner = r"""
________ __                   __                   
\______  \  | ______________  |  | __ ____   ____  
    /    /  |/ /\_  __ \__  \ |  |/ // __ \ /    \   
   /    /|    <  |  | \// __ \|    <\  ___/|   |  \ 
  /____/ |__|_ \ |__|  (____  /__|_ \\___  >___|  / 
              \/            \/     \/    \/     \/  
                                          by 7kraken 
              """

print(REDD + banner + RESETY)

menu = [
    "Puxar Dados",
    "",
    "",
    "",
    ""
]

print(f"{RED}┌─────────────────────────────────{RESET}")

for i, item in enumerate(menu, start=1):
    texto = f"[{i}] {item}"
    print(f"{RED}│ {WHITE}{texto:<30}{RED}│{RESET}")

print(f"{RED}└─────────────────────────────────{RESET}")

escolha = int(input("Digite alguma opção: "))

if escolha == 1:
    os.system("cls")
    RED = "\033[91m"
    WHITE = "\033[97m"
    RESET = "\033[0m"

    menu = [
        "Consultar IP",
        "Consultar CPF",
        "Consultar Nome",
        "",
        ""
    ]

    print(f"{RED}┌─────────────────────────────────{RESET}")

    for i, item in enumerate(menu, start=1):
        texto = f"[{i}] {item}"
        print(f"{RED}│ {WHITE}{texto:<30}{RED}│{RESET}")

    print(f"{RED}└─────────────────────────────────{RESET}")

    escolhapuxar = int(input("Digite alguma opção: "))

    if escolhapuxar == 1:
        os.system("cls")
        ip = input("Digite algum endereço IP: ")
        reqq = requests.get(f"http://ip-api.com/json/{ip}")
        respostaip = reqq.json()

        while respostaip["status"] == "fail":
            os.system("cls")
            print("IP invalido")
            ip = input("Digite algum endereço IP: ")
            reqq = requests.get(f"http://ip-api.com/json/{ip}")
            respostaip = reqq.json()

        print("============= Resultado ==================")
        print(f"IP: {respostaip['query']}")
        print(f"Estado: {respostaip['regionName']}")
        print(f"Cidade: {respostaip['city']}")
        print(f"lat: {respostaip['lat']}")
        print(f"lon: {respostaip['lon']}")
        input("Pressione Enter para continuar...")

    elif escolhapuxar == 2:
        os.system("cls")
        cpff = input("Digite um CPF: ")
        
        try:
            reqcpf = requests.get(f"http://apisbrasilpro.site/api/busca_cpf.php?cpf={cpff}")
            reqcpf.raise_for_status()
            resultadocpf = reqcpf.json()
            
            print(f"CPF: {cpff}")
            print(f"Nome: {resultadocpf.get('NOME', 'N/A')}")
            print(f"Sexo: {resultadocpf.get('SEXO', 'N/A')}")
            print(f"Data de Nascimento: {resultadocpf.get('NASC', 'N/A')}")
            print(f"Nome da Mãe: {resultadocpf.get('NOME_MAE', 'N/A')}")
            print(f"Nome do Pai: {resultadocpf.get('NOME_PAI', 'N/A')}")
            print(f"RG: {resultadocpf.get('RG', 'N/A')}")
            print(f"Renda: {resultadocpf.get('RENDA', 'N/A')}")
            print(f"Titulo de Eleitor: {resultadocpf.get('TITULO_ELEITOR', 'N/A')}")
            print(f"Gmail: {resultadocpf.get('EMAIL', 'N/A')}")
            print(f"Número de Telefone: {resultadocpf.get('TELEFONE', 'N/A')}")
            print(f"Endereços: {resultadocpf.get('ENDERECOS', 'N/A')}")
            input("Pressione Enter para continuar")
            
        except requests.exceptions.RequestException:
            print("api nao respondeu")
            input("Pressione Enter para continuar")
        except ValueError:
            print("Api nao respondeu")
            input("Pressione Enter para continuar")

    elif escolhapuxar == 3:
        os.system("cls")
        nome = input("Digite o Nome Completo da Pessoa: ")
        
        try:
            reqnome = requests.get(f"http://apisbrasilpro.site/api/busca_nome.php?nome={nome}")
            reqnome.raise_for_status()
            resultadonome = reqnome.json()
            
            print("============= Resultado ==================")
            print(f"Nome: {nome}")
            print(f"Dados: {resultadonome}")
            
            if isinstance(resultadonome, list) and len(resultadonome) > 0:
                for item in resultadonome:
                    print(f"\nCPF: {item.get('cpf', 'N/A')}")
                    print(f"Nome: {item.get('nome', 'N/A')}")
                    print(f"Sexo: {item.get('sexo', 'N/A')}")
                    print(f"Nascimento: {item.get('nascimento', 'N/A')}")
            else:
                print("Nenhum dado encontrado para este nome.")
                
            input("Precione enter para continuar")
            
        except requests.exceptions.RequestException:
            print("Api nao respondeu")
            input("Pressione Enter para continuar")
        except ValueError:
            print("API nao respondeu")
            input("Pressione Enter para continuar")

elif escolha == 2:
    print("2")
elif escolha == 3:
    print("3")
elif escolha == 4:
    print("4")

while escolha not in [1, 2, 3, 4]:
    print("Escolha invalida")
    try:
        escolha = int(input("Digite alguma opção: "))
    except:
        print("Escolha invalida")
