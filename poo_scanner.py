#Jeito POO
#nossa planta/molde

class Alvo:
    def __init__(self, ip, portas):
        self.ip = ip
        self.portas = portas
        self.status = 'desconhecido'
        self.vulns = []
        print(f'Novo objeto Alvo criado para o IP: {self.ip}')

    def scan(self):
        print(f'Iniciando scan em {self.ip} nas portas {self.portas}')
        # Simulação de scan
        self.status = 'online'
        self.vulns.append('XSS')
        self.vulns.append('IDOR')
        print(f'Scan concluído. Status{self.status}')

    def report(self):
        print(f'--- Relatório no ip: {self.ip} ---')
        print(f'Status: {self.status}')
        print(f'Portas: {self.portas}')
        print(f'Vulnerabilidades encontradas: {self.vulns}')
        if self.vulns:
            for vuln in self.vulns:
                print(f'\t- {vuln}')
        else:
            print('\tNenhuma vulnerabilidade encontrada.')
        print('----Fim do Relatório----')
# fim da nossa classe

print('criando alvos...')
alvo1 = Alvo('192.168.10.10', [80, 443, 22])
alvo2 = Alvo('192.168.10.11', [8080])

print(f'\nIP do Alvo 1: {alvo1.ip}')
print(f'IP do Alvo 2: {alvo2.ip}')

#alvo1.ip = 'ops, mudei sem querer rsrs :P'
#alvo1.vulns = []
#alvo1.report()

print('\nExecutando ações...')
alvo1.scan()
alvo2.scan()

print('\nGerando relatórios...')
alvo1.report()
alvo2.report()



    

