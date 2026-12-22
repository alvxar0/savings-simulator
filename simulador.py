def formatar_valor(valor):
    return f'R$ {valor:.2f}'

def simular_poupanca(nome, deposito, meses):
    if not isinstance(nome, str) or nome.strip()=='':
        return 'Nome inválido.'
    if not isinstance(deposito, (int, float)) or deposito<=0:
        return 'Depósito inválido.'
    if not isinstance(meses, int) or (meses<1 or meses>24):
        return 'Quantidade de meses inválida.'
    mensagem=f'Plano de {nome.strip().title()}\n'
    total=0

    for i in range(1, meses+1):
        total+=deposito
        marcador=''
        if i%3==0:
            total+=10
            marcador=' (bônus)'
        mensagem+= f'Mês {i}: {formatar_valor(total)}{marcador}\n'

    if total<500:
        mensagem+='Nível: Iniciante'
    elif total<1000:
        mensagem+='Nível: Intermediário'
    else:
        mensagem+='Nível: Avançado'
    return mensagem

def menu():
    while True:
        opcao=input('\n=== Simulador de Poupança ===\n1 - Criar plano\n2 - Sair\nEscolha uma opção: ')
        if opcao=='1':
            nome=input('Qual o seu nome? ')
            try:
                deposito=float(input('Qual será o seu depósito mensal? '))
                meses = int(input('Você deixará o dinheiro na poupança por quantos meses? '))
            except ValueError:
                print('Digite apenas números com "." ao invés de ",".')
                continue
            print(simular_poupanca(nome,deposito,meses))
            reset=input('Deseja realizar outra simulação?\n1 - Sim\n2 - Não\nEscolha uma opção: ')
            if reset!='1':
                print('Obrigado por utilizar meu simulador!')
                break
        elif opcao=='2':
            print('Até logo!')
            break
        else:
            print('Opção inválida.')
menu()