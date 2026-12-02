def saudar(nome: str = "amigo") -> str:
    """Cumprimenta o usuário pelo nome."""
    return f"Olá, {nome}!"


def registrar_pedido(produto: str, quantidade: int) -> str:
    """Registra um pedido com o produto e a quantidade."""
    return f"Pedido registrado: {quantidade} x {produto}."


def despedir() -> str:
    """Despede-se do usuário."""
    return "Tchau! Até a próxima."
