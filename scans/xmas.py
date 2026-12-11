from scapy.all import IP, TCP, ICMP, sr

def xmas_scan(alvo, porta): 
    pacote = IP(dst=alvo)/TCP(dport=porta, flags='FPU')
    respondidos, nao_respondidos = sr(pacote, timeout=2, retry=2, verbose=0)

    if not respondidos:
        return 'aberta|filtrada'

    for pacotes_enviados, resposta in respondidos:
        if resposta.haslayer(TCP) and 'R' in resposta[TCP].flags:
            return 'fechada'

    for pacotes_enviados, resposta in respondidos:
        if resposta.haslayer(ICMP) and resposta[ICMP].type==3 and resposta[ICMP].code in [1, 2, 3, 9, 10, 13]:
            return 'filtrada'
    
            
    return 'desconhecida'