def atualizarAluno(arquivo):
    try:
        # 1. Lê todas as linhas do arquivo
        with open(arquivo, 'rt', encoding='utf-8') as a:
            linhas = a.readlines()

        if not linhas:
            print("Nenhum aluno cadastrado para atualizar.")
            return

        matricula_busca = input("Digite o número da matrícula que deseja atualizar: ").strip()
        encontrou = False
        novas_linhas = []

        # 2. Percorre cada linha procurando a matrícula
        for linha in linhas:
            if linha.startswith(f"Matrícula: {matricula_busca} |"):
                encontrou = True
                print(f"\nRegistro atual -> {linha.strip()}")
                
                # Coleta e trata os novos dados (mantendo o mesmo número de matrícula)
                novo_nome = input("Novo nome do aluno: ").strip().title()
                novo_ano = input("Novo ano de nascimento: ").strip().split('/')[0]
                
                # Monta a linha atualizada
                linha_atualizada = f"Matrícula: {matricula_busca} | Nome: {novo_nome} | Ano: {novo_ano}\n"
                novas_linhas.append(linha_atualizada)
            else:
                # Mantém as outras linhas intactas
                novas_linhas.append(linha)

        # 3. Se encontrou, reescreve o arquivo com os dados atualizados
        if encontrou:
            with open(arquivo, 'wt', encoding='utf-8') as a:
                a.writelines(novas_linhas)
            print("Dados atualizados com sucesso!")
        else:
            print(f"Matrícula {matricula_busca} não encontrada.")

    except FileNotFoundError:
        print("Erro: Arquivo não encontrado!")
    except Exception as erro:
        print(f"Erro ao atualizar os dados: {erro}")



def criarDocumento(arquivo):
    try:
        a = open (arquivo, 'wt+')
        a.close()
    except:
        print('erro ao criar o arquivo')
    else:
        print(f'arquivo criado{arquivo}')


def abrirDocumento(arquivo):
    try:
        a = open(arquivo,'rt')
        a.close()
    except FileNotFoundError:
        return False
    else:
        return True

def lerDocumento(arquivo):
    try:
        with open(arquivo, 'rt', encoding='utf-8') as a:
            print("----------- ALUNOS CADASTRADOS ----------\n")
            conteudo = a.readlines()
            
            if not conteudo:
                print("Nenhum aluno cadastrado até o momento.")
            else:
                for linha in conteudo:
                    print(linha.strip())  # .strip() evita pular duas linhas entre um aluno e outro
                    
    except FileNotFoundError:
        print("Erro: O arquivo ainda não foi criado!")
    except Exception as erro:
        print(f"Erro ao ler o arquivo: {erro}")


def cadastrarAluno(arquivo):
    try:
        # 1. Primeiro coleta os dados do aluno
        nome = input('Nome do aluno: ').strip().title()
        ano_nascimento = input('Ano de nascimento: ').strip().split('/')[0]

        # 2. Só depois de terminar o preenchimento, lê o arquivo e gera a matrícula única
        matriculas = []
        with open(arquivo, 'rt', encoding='utf-8') as a:
            for linha in a:
                if linha.startswith('Matrícula:'):
                    num = int(linha.split('|')[0].replace('Matrícula:', '').strip())
                    matriculas.append(num)

        matricula_gerada = max(matriculas) + 1 if matriculas else 1

        # 3. Monta o dicionário completo e salva no arquivo
        aluno = {
            'matricula': matricula_gerada,
            'nome': nome,
            'ano_nascimento': ano_nascimento
        }

        with open(arquivo, 'at', encoding='utf-8') as a:
            a.write(f"Matrícula: {aluno['matricula']} | Nome: {aluno['nome']} | Ano: {aluno['ano_nascimento']}\n")

        return aluno

    except Exception as erro:
        print(f"Erro ao cadastrar aluno: {erro}")
        return None
def deletarAluno(arquivo):
    try:
        # 1. Lê todas as linhas atuais do arquivo
        with open(arquivo, 'rt', encoding='utf-8') as a:
            linhas = a.readlines()

        if not linhas:
            print("Nenhum aluno cadastrado para deletar.")
            return

        matricula_busca = input("Digite o número da matrícula que deseja deletar: ").strip()
        encontrou = False
        novas_linhas = []

        # 2. Filtra as linhas, mantendo apenas quem NÃO tem a matrícula buscada
        for linha in linhas:
            if linha.startswith(f"Matrícula: {matricula_busca} |"):
                encontrou = True
                print(f"Removendo -> {linha.strip()}")
            else:
                novas_linhas.append(linha)

        # 3. Reescreve o arquivo sem o aluno deletado
        if encontrou:
            with open(arquivo, 'wt', encoding='utf-8') as a:
                a.writelines(novas_linhas)
            print("Aluno deletado com sucesso!")
        else:
            print(f"Matrícula {matricula_busca} não encontrada.")

    except FileNotFoundError:
        print("Erro: Arquivo não encontrado!")
    except Exception as erro:
        print(f"Erro ao deletar o aluno: {erro}")

def consultarAluno(arquivo):
    try:
        with open(arquivo, 'rt', encoding='utf-8') as a:
            matricula_busca = input("Digite o número da matrícula para consulta: ").strip()
            encontrou = False

            for linha in a:
                if linha.startswith(f"Matrícula: {matricula_busca} |"):
                    print("\n--- ALUNO ENCONTRADO ---")
                    print(linha.strip())
                    encontrou = True
                    break  # Para a busca assim que encontrar

            if not encontrou:
                print(f"Nenhum aluno encontrado com a matrícula {matricula_busca}.")

    except FileNotFoundError:
        print("Erro: Arquivo não encontrado!")
    except Exception as erro:
        print(f"Erro ao consultar o arquivo: {erro}")

def linha(txt):
    tan=len(txt)
    print('='*tan)
    print(txt)
    print('='*tan)