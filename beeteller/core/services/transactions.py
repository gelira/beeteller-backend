import random, string
from django.db import transaction
from django.utils import timezone

from core.models import PixMessage

ACCOUNTS = [
    {'nome': 'Flavio José', 'cpfCnpj': '77615678291', 'ispb': '32074986', 'agencia': '0361', 'contaTransacional': '1210098', 'tipoConta': 'CACC'},
    {'nome': 'Maria Silva', 'cpfCnpj': '12345678901', 'ispb': '32074986', 'agencia': '1020', 'contaTransacional': '9988776', 'tipoConta': 'SVGS'},
    {'nome': 'João Souza', 'cpfCnpj': '98765432100', 'ispb': '32074986', 'agencia': '2045', 'contaTransacional': '1122334', 'tipoConta': 'CACC'},
    {'nome': 'Ana Paula', 'cpfCnpj': '45678912345', 'ispb': '32074986', 'agencia': '3051', 'contaTransacional': '5566778', 'tipoConta': 'CACC'},
    {'nome': 'Carlos Mendes', 'cpfCnpj': '32165498712', 'ispb': '32074986', 'agencia': '4012', 'contaTransacional': '3344556', 'tipoConta': 'CACC'},
    {'nome': 'Fernanda Lima', 'cpfCnpj': '65498732109', 'ispb': '60701190', 'agencia': '5023', 'contaTransacional': '7788990', 'tipoConta': 'SVGS'},
    {'nome': 'Ricardo Alves', 'cpfCnpj': '78912345678', 'ispb': '60701190', 'agencia': '6034', 'contaTransacional': '2233445', 'tipoConta': 'SVGS'},
    {'nome': 'Patricia Gomes', 'cpfCnpj': '23456789012', 'ispb': '60701190', 'agencia': '7045', 'contaTransacional': '6677889', 'tipoConta': 'CACC'},
    {'nome': 'Lucas Pereira', 'cpfCnpj': '89012345671', 'ispb': '60701190', 'agencia': '8056', 'contaTransacional': '4455667', 'tipoConta': 'SVGS'},
    {'nome': 'Juliana Costa', 'cpfCnpj': '56789012345', 'ispb': '60701190', 'agencia': '9067', 'contaTransacional': '8899001', 'tipoConta': 'CACC'},
    {'nome': 'Bruno Martins', 'cpfCnpj': '34567890123', 'ispb': '31872495', 'agencia': '1078', 'contaTransacional': '1122443', 'tipoConta': 'CACC'},
    {'nome': 'Camila Rocha', 'cpfCnpj': '90123456789', 'ispb': '31872495', 'agencia': '2089', 'contaTransacional': '5566332', 'tipoConta': 'SVGS'},
    {'nome': 'Eduardo Ramos', 'cpfCnpj': '67890123456', 'ispb': '31872495', 'agencia': '3090', 'contaTransacional': '3344775', 'tipoConta': 'SVGS'},
    {'nome': 'Aline Duarte', 'cpfCnpj': '45612378901', 'ispb': '31872495', 'agencia': '4101', 'contaTransacional': '7788223', 'tipoConta': 'CACC'},
    {'nome': 'Felipe Barros', 'cpfCnpj': '12378945612', 'ispb': '31872495', 'agencia': '5112', 'contaTransacional': '2233998', 'tipoConta': 'CACC'},
    {'nome': 'Sofia Freitas', 'cpfCnpj': '78945612345', 'ispb': '18236120', 'agencia': '6123', 'contaTransacional': '6677554', 'tipoConta': 'CACC'},
    {'nome': 'Gustavo Nunes', 'cpfCnpj': '23489123456', 'ispb': '18236120', 'agencia': '7134', 'contaTransacional': '4455992', 'tipoConta': 'SVGS'},
    {'nome': 'Larissa Teixeira', 'cpfCnpj': '89045612378', 'ispb': '18236120', 'agencia': '8145', 'contaTransacional': '8899117', 'tipoConta': 'SVGS'},
    {'nome': 'Diego Cardoso', 'cpfCnpj': '56712389012', 'ispb': '18236120', 'agencia': '9156', 'contaTransacional': '1122994', 'tipoConta': 'CACC'},
    {'nome': 'Isabela Vieira', 'cpfCnpj': '34589123467', 'ispb': '18236120', 'agencia': '1167', 'contaTransacional': '5566881', 'tipoConta': 'CACC'},
    {'nome': 'Rafael Santana', 'cpfCnpj': '90156723489', 'ispb': '60746948', 'agencia': '2178', 'contaTransacional': '3344886', 'tipoConta': 'SVGS'},
    {'nome': 'Beatriz Melo', 'cpfCnpj': '67823490123', 'ispb': '60746948', 'agencia': '3189', 'contaTransacional': '7788335', 'tipoConta': 'CACC'},
    {'nome': 'Pedro Henrique', 'cpfCnpj': '45678901234', 'ispb': '60746948', 'agencia': '4190', 'contaTransacional': '2233447', 'tipoConta': 'CACC'},
    {'nome': 'Luana Borges', 'cpfCnpj': '12345678909', 'ispb': '60746948', 'agencia': '5201', 'contaTransacional': '6677882', 'tipoConta': 'SVGS'},
    {'nome': 'Vinicius Castro', 'cpfCnpj': '78901234567', 'ispb': '60746948', 'agencia': '6212', 'contaTransacional': '4455663', 'tipoConta': 'SVGS'},
    {'nome': 'Helena Pires', 'cpfCnpj': '23456789098', 'ispb': '58160789', 'agencia': '7223', 'contaTransacional': '8899004', 'tipoConta': 'CACC'},
    {'nome': 'Thiago Moreira', 'cpfCnpj': '89012345679', 'ispb': '58160789', 'agencia': '8234', 'contaTransacional': '1122446', 'tipoConta': 'SVGS'},
    {'nome': 'Manuela Lopes', 'cpfCnpj': '56789012349', 'ispb': '58160789', 'agencia': '9245', 'contaTransacional': '5566339', 'tipoConta': 'CACC'},
    {'nome': 'André Oliveira', 'cpfCnpj': '34567890129', 'ispb': '58160789', 'agencia': '1256', 'contaTransacional': '3344772', 'tipoConta': 'CACC'},
    {'nome': 'Gabriela Farias', 'cpfCnpj': '90123456781', 'ispb': '58160789', 'agencia': '2267', 'contaTransacional': '7788226', 'tipoConta': 'SVGS'}
]

CHARSET = string.ascii_letters + string.digits

def generate_random_str(length):
    return ''.join(random.choices(CHARSET, k=length))

def generate_end_to_end_id(ispb, moment):
    moment_str = moment.strftime('%Y%m%d%H%M')
    random_suffix = generate_random_str(11)

    return f'E{ispb}{moment_str}{random_suffix}'

def generate_random_value():
    base_value = random.random()
    p = random.randint(1, 5)

    return base_value * (10 ** p)

def extract_data(preffix, account):
    return {
        f'{preffix}Nome': account['nome'],
        f'{preffix}CpfCnpj': account['cpfCnpj'],
        f'{preffix}Ispb': account['ispb'],
        f'{preffix}Agencia': account['agencia'],
        f'{preffix}ContaTransacional': account['contaTransacional'],
        f'{preffix}TipoConta': account['tipoConta'],
    }

def create_transactions_randomly(ispb, quantity):
    ispb_accounts = []
    remaining_accounts = []

    for account in ACCOUNTS:
        if account['ispb'] == ispb:
            ispb_accounts.append(account)
        else:
            remaining_accounts.append(account)

    if len(ispb_accounts) == 0:
        return

    with transaction.atomic():
        for _ in range(quantity):
            recebedor = random.choice(ispb_accounts)
            pagador = random.choice(remaining_accounts)

            moment = timezone.now()
            end_to_end_id = generate_end_to_end_id(pagador['ispb'], moment)

            PixMessage.objects.create(
                campoLivre='',
                endToEndId=end_to_end_id,
                valor=generate_random_value(),
                txId=generate_random_str(26),
                dataHoraPagamento=moment,
                **extract_data('pagador', pagador),
                **extract_data('recebedor', recebedor),
            )
