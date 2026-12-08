"""Estruturas de dados e validacao rigorosa de entradas externas."""
import ipaddress
import math
import re
from dataclasses import dataclass, field
from urllib.parse import urlsplit


def _validate_public_https_url(value: str) -> None:
    """Aceita apenas URLs HTTPS publicas; nunca resolve ou acessa o host."""
    if any(ord(char) < 32 or char.isspace() for char in value):
        raise ValueError("URL contem caracteres de controle ou espacos.")
    try:
        parsed = urlsplit(value)
        hostname = parsed.hostname
        port = parsed.port
    except ValueError as exc:
        raise ValueError("URL invalida.") from exc

    if parsed.scheme.lower() != "https" or not parsed.netloc or not hostname:
        raise ValueError("URL deve utilizar HTTPS e conter um host.")
    if parsed.username is not None or parsed.password is not None:
        raise ValueError("URL nao pode conter credenciais.")
    if port not in (None, 443):
        raise ValueError("Apenas a porta HTTPS padrao e permitida.")

    host = hostname.rstrip(".").lower()
    if not host or host == "localhost" or host.endswith((".localhost", ".local", ".internal", ".test", ".invalid")):
        raise ValueError("Hosts locais ou reservados nao sao permitidos.")
    try:
        address = ipaddress.ip_address(host)
    except ValueError:
        try:
            ascii_host = host.encode("idna").decode("ascii")
        except UnicodeError as exc:
            raise ValueError("Nome de host invalido.") from exc
        labels = ascii_host.split(".")
        label_pattern = re.compile(r"^[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?$")
        # Alguns parsers aceitam IPv4 em formatos nao canonicos (inteiro,
        # hexadecimal ou misto). Rejeita hosts cujos labels formam esse padrao.
        ipv4_component = re.compile(r"^(?:[0-9]+|0x[0-9a-f]+)$")
        noncanonical_ipv4 = len(labels) <= 4 and all(
            ipv4_component.fullmatch(label) for label in labels
        )
        if (
            len(labels) < 2
            or any(not label_pattern.fullmatch(label) for label in labels)
            or noncanonical_ipv4
        ):
            raise ValueError("Nome de host invalido ou endereco IP nao canonico.")
    else:
        if not address.is_global:
            raise ValueError("Enderecos IP privados ou reservados nao sao permitidos.")


@dataclass
class Opportunity:
    title: str
    description: str
    budget: float | None = None
    currency: str = "BRL"
    deadline_days: int | None = None
    required_skills: list[str] = field(default_factory=list)
    source_url: str | None = None

    def __post_init__(self):
        if not isinstance(self.title, str) or not self.title.strip() or len(self.title) > 500:
            raise ValueError("Titulo deve ser texto nao vazio com ate 500 caracteres.")
        if not isinstance(self.description, str) or len(self.description) > 20000:
            raise ValueError("Descricao deve ser texto com ate 20000 caracteres.")
        if self.budget is not None:
            if isinstance(self.budget, bool) or not isinstance(self.budget, (int, float)):
                raise ValueError("Orcamento deve ser numerico.")
            if not math.isfinite(self.budget) or self.budget < 0:
                raise ValueError("Orcamento deve ser finito e nao negativo.")
        if not isinstance(self.currency, str) or not re.fullmatch(r"[A-Z]{3}", self.currency):
            raise ValueError("Moeda deve ser um codigo ISO de tres letras maiusculas.")
        if self.deadline_days is not None and (
            isinstance(self.deadline_days, bool)
            or not isinstance(self.deadline_days, int)
            or self.deadline_days <= 0
        ):
            raise ValueError("Prazo deve ser um numero inteiro positivo de dias.")
        if not isinstance(self.required_skills, list) or len(self.required_skills) > 100:
            raise ValueError("Competencias devem ser uma lista com ate 100 itens.")
        if any(not isinstance(skill, str) or not skill.strip() or len(skill) > 100 for skill in self.required_skills):
            raise ValueError("Cada competencia deve ser texto nao vazio com ate 100 caracteres.")
        if self.source_url is not None:
            if not isinstance(self.source_url, str) or len(self.source_url) > 2048:
                raise ValueError("URL de origem deve ser texto com ate 2048 caracteres.")
            _validate_public_https_url(self.source_url)


@dataclass
class Assessment:
    score: int
    fit: str
    reasons: list[str]
    cautions: list[str]
    recommendation: str
