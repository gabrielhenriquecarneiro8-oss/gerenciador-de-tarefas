from time import sleep
tarefas = [ ]
print('=' * 30)
print('{:^30}' .format('GERENCIADOR DE TAREFAS'))
print('=' * 30)
while True:
    print('''
[1] Adicionar tarefa
[2] Listar tarefas
[3] Concluir tarefa
[4] Excluir tarefa
[5] Sair''')
    op = int(input('Escolha uma opção: '))
    print('=' * 15)
    if op == 1:
        cont = 'S'
        while cont == 'S':
            adctarefa = str(input('Digite a tarefa para ser adicionada: '))
            tarefas.append(adctarefa)
            print('=' * 15)
            cont = ' '
            while cont not in 'SN':
                cont = str(input('Deseja continuar adicionando tarefas? [S/N]: ')).strip().upper()[0]
                print('=' * 15)
    elif op == 2:
        if len(tarefas) == 0:
            print('Lista vazia!')
        else:
            for indice, tarefa in enumerate(tarefas, start = 1):
                print(f'{indice} {tarefa}')
        print('=' * 15)
    elif op == 3:
        if not tarefas:
            print('Não há tarefas na lista para serem concluídas')
            print('=' * 15)
            sleep(1)
        else:
            for conclui, tarefa in enumerate(tarefas):
                print(f'{conclui + 1} - {tarefa}')
            conclui = int(input('Selecione a tarefa para marcar como concluída: '))
            while conclui < 1 or conclui > len(tarefas):
                conclui = int(input('Escolha uma tarefa válida: '))
            if 'Concluída' in tarefas[conclui - 1]:
                print('Essa tarefa já foi concluída!')
            else:
                tarefas[conclui - 1] += ' - Concluída'
                print('Tarefa concluída com sucesso!')
        print('=' * 15)
    elif op == 4:
        if not tarefas:
            print('Não existem tarefas cadastradas!')
            print('=' * 15)
            sleep(1)
        else:
            for remove, tarefa in enumerate(tarefas):
                print(f'{remove +1} - {tarefa}')
            remove = int(input('Qual tarefa deseja excluir? '))
            while remove < 1 or remove > len(tarefas):
                remove = int(input('Escolha uma tarefa válida: '))
            tarefas.pop(remove - 1)
            print('Tarefa removida com sucesso!')
        print('=' * 15)
    elif op == 5:
        print('Encerrando o programa...')
        sleep(1)
        break
    else:
        print('Opção inválida')
print('Gerenciador de tarefas finalizado com SUCESSO! Obrigado e volte sempre.')
print(f'O gerenciador de tarefas foi finalizado tendo ')
