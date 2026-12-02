import funcao


lista_estudante=[]





doc='documentação.txt'
if not funcao.abrirDocumento(doc):
   funcao.criarDocumento(doc)






def linha(txt):
    tan=len(txt)
    print('='*tan)
    print(txt)
    print('='*tan)


print("-----------CADASTRO DE ALUNOS ----------\n")

contador_matricula=1
print('''1-matricular um aluno
2-lista aluno 
3-dados do aluno 
4-desmatricular aluno\n
5-atualizar aluno''' )






while True:
#condições de escolhas do sistema
    dados_alunos={}


    escolha=int(input("digite a opção desejada: "))
    if escolha == 1:
        funcao.cadastrarAluno(doc)
        print("-----------ALUNO MATRICULADO ----------\n")
    elif escolha == 2:
        # Mostrando os alunos cadastrados.
        funcao.lerDocumento(doc)
    elif escolha == 3: 
            funcao.consultarAluno(doc)
    elif escolha == 4: 
         funcao.deletarAluno(doc)
    elif escolha == 5:
        funcao.atualizarAluno(doc)

       


    
    print("-"*10)
    para=str(input("deseja parar (s/n) "))
    if para in 'Ss':
        break


