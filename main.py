'''
O main.py atua como o orquestrador do sistema. Eu segui o padrão de modularização, importando apenas o que é necessário de cada camada (models e services).
Um ponto crucial que apliquei foi o bloco if name =="main", que é uma converção fundamental em Python para garantir que o script se comporte corretamernte como um módulo ou com um executável independente.
Observe que o código demonstra um acoplamento fraco: o arquivo principal não conhece as regras de negócio internas do serviço de acesso, ele apenas consome a interface disponível. Isso torna o sistema mais fácil de testar e escalar, permitindo que a lódica de sergurança evolua sem impactar o ponto de entrada da aplicação.
'''

from src.models import Usuario
from src.services import GerenciadorAcesso

def executar_simulacao():
    user_lana = Usuario("Vitor","Desenvolvedor")
    acao = "visualizar"

    print(f"--- Iniciando validação para : {user_lana.nome} ---")

    if GerenciadorAcesso.validar_permissao(user_lana, acao):
        print(f"SUCESSO, acesso permitido para '{acao}'.")
    else:
        print(f"ERRO DE SEGURANÇA: O cargo '{user_lana.cargo}' não pode '{acao}'.")

if __name__ == "__main__":
    executar_simulacao()
