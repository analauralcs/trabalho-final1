from gerenciador import Gerenciador
from atendimentorotina import AtendimentoRotina
from consultaespecial import ConsultaEspecial
from emergencia import AtendimentoEmergencia

from errolistavazia import ErroListaVazia
from erroatendimentofinalizado import ErroAtendimentoFinalizado
from errotipoatendimento import ErroTipoAtendimento
from cadastro import Cadastro
from cadastroanimal import CadastrarAnimal
from cadastrotutor import CadastrarTutor
from cadastroprofissional import CadastrarProfissional

def main():
    sistema = Gerenciador()

    # LISTAS VAZIAS
    animais = []
    tutores = []
    profissionais = []
    datas = []
    horarios = []

    while True:
        print("\n========== CLÍNICA PATINHAS & CIA ==========")
        print("1. Cadastrar animal e tutor")
        print("2. Cadastrar profissional")
        print("3. Agendar atendimento")
        print("4. Registrar procedimento")
        print("5. Listar atendimentos")
        print("6. Listar cadastros")
        print("0. Sair")
        print("============================================")

        opcao = input("Escolha uma opção: ").strip()

        # CADASTRAR ANIMAL E TUTOR
        if opcao == "1":
            animaloututor = input("Você deseja cadastrar um animal ou um tutor?")
            if animaloututor.lower()!="animal" and animaloututor.lower()!= "tutor":
                print("erro! Opção inválida")
            elif animaloututor.lower() == "animal":
                CadastrarAnimal.cadastrar(CadastrarAnimal([]))
            elif animaloututor.lower() == "tutor":
                CadastrarTutor.cadastrar(CadastrarTutor([]))
            

        # CADASTRAR PROFISSIONAL
        elif opcao == "2":
           CadastrarProfissional.cadastrar(CadastrarProfissional([]))
            # profissional = input("Nome do profissional: ").strip()

            # if profissional == "":
            #     print("ERRO: O nome do profissional não pode ficar vazio.")

            # else:
            #     profissionais.append(profissional)
            #     print("Profissional cadastrado com sucesso!")

        # AGENDAR ATENDIMENTO
        elif opcao == "3":

            if not animais or not profissionais:
                print("Cadastre pelo menos um animal e um profissional.")

            else:
                print("\n--- ANIMAIS CADASTRADOS ---")

                for i, animal in enumerate(animais):
                    print(f"{i} - {animal}")

                try:
                    indice_animal = int(input("Escolha o animal: "))

                    if indice_animal < 0 or indice_animal >= len(animais):
                        print("ERRO: Animal não encontrado.")

                    else:
                        animal = animais[indice_animal]

                        print("\n--- PROFISSIONAIS CADASTRADOS ---")

                        for i, profissional in enumerate(profissionais):
                            print(f"{i} - {profissional}")

                        indice_prof = int(input("Escolha o profissional: "))

                        if indice_prof < 0 or indice_prof >= len(profissionais):
                            print("ERRO: Profissional não encontrado.")

                        else:
                            profissional = profissionais[indice_prof]

                            data = input("Data (dd/mm): ").strip()
                            horario = input("Horário (hh:mm): ").strip()
                            tipo = input("Tipo (rotina/especial/emergencia): ").strip().lower()

                            if data == "":
                                print("ERRO: A data não pode ficar vazia.")

                            elif horario == "":
                                print("ERRO: O horário não pode ficar vazio.")

                            elif tipo == "":
                                print("ERRO: O tipo de atendimento não pode ficar vazio.")

                            else:
                                try:
                                    sistema.agendar_atendimento(
                                        animal, profissional, data, horario, tipo
                                    )

                                    datas.append(data)
                                    horarios.append(horario)

                                    print("Atendimento agendado com sucesso!")

                                except ErroTipoAtendimento as e:
                                    print(f"ERRO: {e}")

                                except Exception as e:
                                    print(f"ERRO INESPERADO: {e}")

                except ValueError:
                    print("ERRO: Digite um número válido.")

        # REGISTRAR PROCEDIMENTO
        elif opcao == "4":
            nome_proc = input("Nome do procedimento: ").strip()

            if nome_proc == "":
                print("ERRO: O nome do procedimento não pode ficar vazio.")

            else:
                try:
                    valor_proc = float(input("Valor do procedimento: R$ "))

                    if valor_proc <= 0:
                        print("ERRO: O valor deve ser maior que zero.")

                    else:
                        sistema.registrar_procedimento(nome_proc, valor_proc)
                        print("Procedimento registrado!")

                except ValueError:
                    print("ERRO: Digite um valor numérico válido.")

                except ErroListaVazia as e:
                    print(f"ERRO: {e}")

                except ErroAtendimentoFinalizado as e:
                    print(f"ERRO: {e}")

        # LISTAR ATENDIMENTOS
        elif opcao == "5":
            print("\n--- LISTA DE ATENDIMENTOS ---")

            if not sistema.lista_atendimentos:
                print("A lista está vazia.")

            else:
                for i, at in enumerate(sistema.lista_atendimentos):
                    valor = at.calcular_valor()

                    print(
                        f"\n[{i}] Animal: {at.animal} | "
                        f"Profissional: {at.profissional} | "
                        f"Data: {at.data} | "
                        f"Horário: {at.horario} | "
                        f"Status: {at.status} | "
                        f"Valor: R$ {valor:.2f}"
                    )

                    if at.procedimentos:
                        print("Procedimentos:")

                        for p in at.procedimentos:
                            print(
                                f"- {p['nome']}: R$ {p['valor']:.2f}"
                            )

        # LISTAR CADASTROS
        elif opcao == "6":
            print("\n--- ANIMAIS E TUTORES ---")

            if not animais:
                print("Nenhum animal cadastrado.")

            else:
                for i, animal in enumerate(animais):
                    print(f"Animal: {animal} | Tutor: {tutores[i]}")

            print("\n--- PROFISSIONAIS ---")

            if not profissionais:
                print("Nenhum profissional cadastrado.")

            else:
                for profissional in profissionais:
                    print(profissional)

        # SAIR
        elif opcao == "0":
            print("Encerrando o sistema...")
            break

        else:
            print("ERRO: Opção inválida!")

# valor1 = AtendimentoRotina("07/10", "10;30")
# valor2 = AtendimentoEmergencia("08/10", "11:15")
# valor3 = ConsultaEspecial("Francisca", "Yan", "Raio-X", 40.00, "10/10","14:00")
if __name__ == "__main__":
    main()