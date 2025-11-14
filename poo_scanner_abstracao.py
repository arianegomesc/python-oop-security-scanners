#Jeito POO
#nossa planta/molde

#polimorfismo com herança

'''Polimorfismo em programação orientada a objetos é a capacidade de objetos de
classes diferentes responderem à mesma mensagem (chamada de método) de maneiras distintas.
Isso permite que o mesmo método tenha diferentes implementações dependendo da classe que o chama,
tornando o código mais flexível, extensível e fácil de manter. '''


import abc


# classe pai(base)
class Scanner(abc.ABC):
    def __init__(self, ip_alvo):
        self._ip = ip_alvo
        self.ferramenta_nome = 'Scanner Base'
        self.timeout = 60
        print(f'Scanner Base configurado para {self._ip}')

    def get_ip(self):
        return self._ip
    
    @abc.abstractmethod
    def executar_scan(self):
        print(f'Executando scan base: {self.ferramenta_nome} em {self._ip}')
        #simulação de scan
        print(f'[{self.ferramenta_nome}]verificando se o alvo está acordado - ping')
        print(f'scan base concluído em {self.timeout} segundos')

    def report(self):
        print(f'---Relatório genérico: {self.get_ip()}---')

    def __str__(self):
        return f'Ferramenta de Scan: {self.ferramenta_nome} | Alvo: {self._ip}'
    
    def __repr__(self):
        return f'Scanner(ip_alvo=\'{self._ip}\')'


#classe filha(específica)
class PortScanner(Scanner):
    def __init__(self, ip_alvo, portas):
        super().__init__(ip_alvo)
        
        self.portas_alvo = portas
        self.ferramenta_nome = '*** SIMULAÇÃO *** - NMAP'
        print(f'PortScanner configurado para as portas: {self.portas_alvo}')

    def executar_scan(self):
        print(f'iniciando o scan de portas em {self.get_ip()}')

        super().executar_scan()

        #aqui seria esperada a lógica do funcionamento do scan de portas
        print(f'{self.ferramenta_nome} iniciando scan de portas em {self._ip}')
        for porta in self.portas_alvo:
            print(f'{self.ferramenta_nome}... checando portas em: {porta}...')
        print(f'{self.ferramenta_nome} portas abertas encontradas em [{','.join(map(str,self.portas_alvo))}]')

# classe filha 2 (específica)
class VulnScanner(Scanner):
    def __init__(self, ip_alvo, scripts_nse):
        super().__init__(ip_alvo)
        self.scripts_nse = scripts_nse
        self.ferramenta_nome = 'VulnScanner'
        self.timeout = 300

    def executar_scan(self):
            print(f'iniciando o scan com scripts: {self.scripts_nse}')
            super().executar_scan()
            print(f'iniciano scan de vulnerabilidades...')
            print(f'encontrado: MS17-010(EternalBlue)')

# como usar

print('\n' + '='*30)
print('--- testando Poliformismo ---')
print('='*30)

#
ps_para_print = PortScanner('1.1.1.1', [80])
print('\n\nTestando o que o __str__ vai fazer')
print(ps_para_print)

print('\n\nTestando o que o __repr__ vai fazer')
print(repr(ps_para_print))

print('\n\nE se eu tentar criar uma classe abstrata?')

try:
    scanner_abstrato = Scanner('8.8.8.8')
except TypeError as e:
    print(f'Erro capturado: {e}')
    print('Sucesso, não podemos instalar uma classe abastrata diretamente!')


#


ps = PortScanner('127.0.12.4', [3342,52,8080])
vs = VulnScanner('10.11.10.11', ['smb_vuln', 'http_vuln', 'vulns_em_geral'])

minhas_ferramentas = [ps, vs]

print(f'\nTemos {len(minhas_ferramentas)} para rodar.')

def pentest(lista_de_scanners):
    print('\n*** INICIANDO PENTEST AUTOMATIZADO ***')   #ILUSTRATIVO (não existe pentest automatizado assim)
    for ferramenta in lista_de_scanners:
        print(f'\n---> Próxima ferramenta: {ferramenta}')
        ferramenta.executar_scan()
        print('-'*20)
    print('*** PENTEST AUTOMATIZADO CONCLUÍDO ***')

pentest(minhas_ferramentas)



