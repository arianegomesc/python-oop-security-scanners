#Jeito POO
#nossa planta/molde

#classe pai(base)

class Scanner:
    def __init__(self, ip_alvo):
        self._ip = ip_alvo
        self.ferramenta_nome = 'Scanner Base'
        self.timeout = 60
        print(f'Scanner Base configurado para {self._ip}')

    def get_ip(self):
        return self._ip
    
    def executar_scan(self):
        print(f'Executando scan base: {self.ferramenta_nome} em {self._ip}')
        #simulação de scan
        print('Verificando se o alvo está acordado - ping')
        print(f'Scan base concluído em {self.timeout} segundos')

    def report(self):
        print(f'---Relatório genérico: {self.get_ip()}---')

#classe filha(específica)
class PortScanner(Scanner):
    def __init__(self, ip_alvo, portas):
        super().__init__(ip_alvo)
        
        self.portas_alvo = portas
        self.ferramenta_nome = '*** SIMULAÇÃO *** -NMAP'
        print(f'PortScanner configurado para as portas: {self.portas_alvo}')

    def scan_portas(self):
        print(f'iniciando o scan de portas em {self.get_ip()}')
        #aqui seria esperada a lógica do funcionamento do scan de portas
        print(f'portas abertas: {self.portas_alvo}')

class VulnScanner(Scanner):
    def __init__(self, ip_alvo, scripts_nse):
        super().__init__(ip_alvo)
        self.scripts_nse = scripts_nse
        self.ferramenta_nome = 'VulnScanner'
        self.timeout = 300

    def scan_vuln(self):
            print(f'iniciando o scan com scripts: {self.scripts_nse}')
            print(f'encontrado: MS17-010(EternalBlue)')

# como usar

print('\nCriando alvos')

ps = PortScanner('127.0.12.4', [3342,52,8080])
vs = VulnScanner('10.11.10.11', ['smb_vuln', 'http_vuln', 'vulns_em_geral'])

ps.executar_scan()
ps.scan_portas()

vs.executar_scan()
vs.scan_vuln()

print(f'IP do PortScanner: {ps.get_ip()}')
print(f'Timeout do VulnScanner: {vs.timeout} segundos')


