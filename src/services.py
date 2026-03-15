'''
Neste módulo, eu implementei a lógica de RBAC (Controle de Acesso Baseado em Funções) seguindo o padrão de Serviços de Orietação a Objetos.
Um ponto importante é o uso do @classmethod , que permite que a validação seja feita de forma eficiente sem instaciar uma classe desnecessariamente. Também apliquei o conceito de Programação Defensiva ao utilizar o método .get() com um fallback para lista vazia, garantindo que o sistema seja resiliente a cargos não mapeados.
Alem disso, utilizei o Type Hinting do Python para garantir que qualquer desenvolvedor que utilize esse serviço saiba exatamente quais tipos de dadps são esperados e retornados, facilitando a manutenção e a integração com outras APIs.
'''
from typing import List, Dict
from src.models import Usuario

class GerenciadorAcesso:
    _Regras: Dict[str, List[str]] = {
        "ADMIN": ["visualizar", "editar", "deletar", "gerir_usuarios"],
        "DESENVOLVEDOR": [ "visualizar", "editar", "deploy"],
        "ESTAGIARIO": ["visualizar"] 
    }

    @classmethod
    def validar_permissao(cls, usuario: Usuario, acao: str) -> bool:
        permissoes_do_cargo = cls._Regras.get(usuario.cargo.upper(), [])
        return acao in permissoes_do_cargo