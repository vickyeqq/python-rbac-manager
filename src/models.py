'''
Aqui eu defini a Entity Model do usuário. Utilizei o paradigma de orietação a objetos para garantir que a informação de identidade seja tratada como uma entidade unica dento do sistema de IAM.
Apliquei Type Hinting para garantir a integridade dos dados desde a entrada utilizei Docstrings para mantes o padrão de Clean Code. Minha preocupação aqui foi o Principio da Responsabilidade Única: Esta classe foca exclusivamente na representação do colaborador, deixando a lógica de permissões para a camada de serviço.
'''

class Usuario:
    def __init__(self, nome:str , cargo: str):
        self.nome = nome
        self.cargo = cargo