from scapy.all import IP, UDP, ICMP, sr

def udp_scan(alvo, porta): 
    
    pacote = IP(dst=alvo)/UDP(dport=porta)
    respondidos, nao_respondidos = sr(pacote, timeout=2, retry=2, verbose=0)

    if not respondidos:
        return 'aberta|filtrada'

    for pacotes_enviados, resposta in respondidos:
        if resposta.haslayer(UDP):
            return 'aberta'

        elif resposta.haslayer(ICMP) and resposta[ICMP].type==3 and resposta[ICMP].code==3:
            return 'fechada'
        elif resposta.haslayer(ICMP) and resposta[ICMP].type==3 and resposta[ICMP].code in [1, 2, 9, 10, 13]:
            return 'filtrada'
        
    return 'desconhecida'