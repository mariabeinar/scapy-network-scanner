import ipaddress
import socket
from urllib.parse import urlsplit
from scans.syn import syn_scan
from scans.udp import udp_scan
from scans.xmas import xmas_scan


def banner():
    print("""
---------------------------------------------------
                  PORT SCANNER 
                SYN | UDP | XMAS
---------------------------------------------------

ESCOLHA UMA OPCAO:
[0] SAIR
[1] SYN SCAN
[2] UDP SCAN
[3] XMAS SCAN
[4] TODOS OS SCANS ACIMA
""")

        
def escolha():
    opcao = input("Opção: \n").strip()
    
    if opcao == '0':
        print ("[*] Encerrando scanner...")
        return opcao
    
    elif opcao in ['1', '2', '3', '4']:
        return opcao
    
    else:
        print ("[!] Opção inválida")
        return None


def validar_alvo():
    alvo_original = input("Digite o IP, domínio ou URL do alvo: \n").strip()

    if not alvo_original:
          print("Entrada vazia. Digite um IP, domínio ou URL.")
          return None
    
    try:
        alvo = alvo_original

        if "://" not in alvo:
            alvo = "//" + alvo

        partes = urlsplit(alvo)
        host = partes.hostname
        porta_url = partes.port

        if host is None:
            print("[!] Alvo inválido.")
            return None

        if partes.scheme and partes.scheme not in ['http', 'https']:
            print("[!] Utilize HTTP ou HTTPS.")
            return None

        try:
            ip = str(ipaddress.IPv4Address(host))
            tipo = "IP"

            print("[*] Tipo de alvo: IP")

            try:
                hostname = socket.gethostbyaddr(ip)[0]
                print(f"[*] Nome associado ao IP: {hostname}")

            except (socket.herror, socket.gaierror):
                hostname = "Nao encontrado"
                print("[*] Nao foi encontrado um nome associado a esse IP.")

        except ipaddress.AddressValueError:


            tipo = "DOMINIO"

            print("[*] Tipo de alvo: DOMINIO")

            try:
                ip = socket.gethostbyname(host)
                hostname = host

                print(f"[*] Endereço: {host} -> {ip}")

            except socket.gaierror:
                print("[!] Nao foi possivel resolver o dominio.")
                return None

        return {
            "alvo": alvo_original,
            "tipo": tipo,
            "ip": ip,
            "hostname": hostname,
            "porta_url": porta_url
        }

    except ValueError:
        print("[!] URL ou porta inválida.")
        return None

def coletar_portas():
    print("""
Como deseja informar as portas?
[1] Intervalo de portas
[2] Portas específicas
""")

    tipo_porta = input("Opção: ").strip()

    if tipo_porta == '1':
        porta_inicial = input("Digite a primeira porta: ").strip()
        porta_final = input("Digite a segunda porta: ").strip()

        if porta_inicial.isdigit() and porta_final.isdigit() and 1 <= int(porta_inicial) <= int(porta_final) <= 65535:

            return list(range(int(porta_inicial), int(porta_final) + 1))

        else:
            print("[!] Intervalo de portas inválido.")
            return None

    elif tipo_porta == '2':
        entradas = input("Digite as portas separadas por vírgula: ").split(",")

        entradas = [p.strip() for p in entradas]

        if entradas and all(p.isdigit() and 1 <= int(p) <= 65535 for p in entradas):
            return list(dict.fromkeys(int(p) for p in entradas))

        else:
            print("[!] Porta(s) inválidas.")
            return None

    else:
        print("[!] Opção inválida.")
        return None

def rodar_scan(opcao, alvo, portas):

    print(f"""
===================================================
              RESULTADO DA VARREDURA
===================================================
Alvo: {alvo}
Total de portas: {len(portas)}
===================================================
""")
        
    if opcao == '1':
        nome = "SYN"
    elif opcao == '2':
        nome = "UDP"
    elif opcao == '3':
        nome = "XMAS"
    else:
        nome = "SYN + UDP + XMAS"

    print(f"\n{nome} SCAN")

    if opcao == '1':
            for porta in portas:
                print(f"Porta {porta}: {syn_scan(alvo, porta)}")

    elif opcao == '2':
            for porta in portas:
                print(f"Porta {porta}: {udp_scan(alvo, porta)}")

    elif opcao == '3':
            for porta in portas:
                print(f"Porta {porta}: {xmas_scan(alvo, porta)}")

    elif opcao == '4':
            for porta in portas:
                syn = syn_scan(alvo, porta)
                udp = udp_scan(alvo, porta)
                xmas = xmas_scan(alvo, porta)
            
                print(f"""
    PORTA {porta}
--------------------------------
  SYN SCAN  : {syn}
  UDP SCAN  : {udp}
  XMAS SCAN : {xmas}
""")

def menu_retorno():
    print("""
--------------------------------------------
          VARREDURA CONCLUIDA!
--------------------------------------------

 [1] VOLTAR AO MENU
 [0] SAIR DO SCANNER""")
    while True:  
        resposta = input("Opção: ").strip()
    
        if resposta == '1':
            return True
        elif resposta == '0':
            print("[*] Encerrando scanner...")
            return False
        else:
            print("[!] Opção inválida. Tente novamente...")

def main():
      while True:
            banner()
            opcao = escolha()
            if opcao is None:
                continue
            elif opcao == '0':
                break

            alvo = validar_alvo()
            if alvo is None:
                continue

            portas = coletar_portas()
            if portas is None:
                continue

            if alvo["porta_url"] is not None:
                portas.append(alvo["porta_url"])
                portas = list(dict.fromkeys(portas))
                print(f"[*] Porta da URL adicionada: {alvo['porta_url']}")

            rodar_scan(opcao, alvo["ip"], portas)

            if not menu_retorno():
                break

if __name__ == "__main__":
    main()