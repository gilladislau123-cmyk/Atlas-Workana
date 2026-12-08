"""Normalização de texto para comparações."""
import unicodedata


def normalize(value: str) -> str:
    """Minúsculas, sem acentos, sem caracteres invisíveis e com espaços simples."""
    decomposed = unicodedata.normalize("NFKD", value.casefold())
    visible = "".join(
        char for char in decomposed
        if not unicodedata.combining(char) and unicodedata.category(char) != "Cf"
    )
    return " ".join(visible.split())
