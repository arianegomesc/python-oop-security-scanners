alvo_ip = "192.168.10.10"
alvo_porta = [80, 443, 22]
alvo_status = "online"

alvo2_ip = "192.168.10.11"
alvo2_porta = [8080]
alvo2_status = "online"

def scan_alvo(ip, porta):
    print(f"escaneando {ip} nas portas {porta}")
    return True

def gerar_report(ip, status):
    print(f"relatório para {ip}: status {status}")

scan_alvo(alvo_ip, alvo_porta)
gerar_report(alvo_ip, alvo_status)

#código espaguete, ruim

