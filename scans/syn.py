from scapy.all import IP, TCP, ICMP, sr

def syn_scan(alvo, porta):

    pacote = IP(dst=alvo)/TCP(dport=porta, flags='S')
    respondidos, nao_respondidos = sr(pacote, timeout=2, retry=2, verbose=0) 

    if not respondidos:
        return 'filtrada'

    for pacotes_enviados, resposta in respondidos:
        if resposta.haslayer(TCP):
            flags = resposta[TCP].flags 
            if 'S' in flags and 'A' in flags:
                return 'aberta'
            if 'R' in flags: 
                return 'fechada'

        elif resposta.haslayer(ICMP) and resposta[ICMP].type==3 and resposta[ICMP].code in [1, 2, 3, 9, 10, 13]:
             return 'filtrada'
        
    return 'desconhecida'