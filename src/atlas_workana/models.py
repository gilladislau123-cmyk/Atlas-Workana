"""Estruturas de dados e validação rigorosa de entradas externas."""
import ipaddress
import re
from dataclasses import dataclass, field
from urllib.parse import urlsplit

MAX_BUDGET = 10**12
RESERVED_SUFFIXES = (
    ".localhost", ".local", ".internal", ".test", ".invalid", ".lan", ".home.arpa",
)
NAT64 = ipaddress.ip_network("64:ff9b::/96")


def _validate_public_https_url(value: str) -> None:
    if "\\" in value or any(not char.isprintable() or char.isspace() for char in value):
        raise ValueError("URL contém caracteres de controle, espaços ou barra invertida.")
    try:
        parsed = urlsplit(value)
        hostname, port = parsed.hostname, parsed.port
    except ValueError as exc:
        raise ValueError("URL inválida.") from exc
    if parsed.scheme.lower() != "https" or not parsed.netloc or not hostname:
        raise ValueError("URL deve utilizar HTTPS e conter host.")
    if parsed.username is not None or parsed.password is not None:
        raise ValueError("URL não pode conter credenciais.")
    if port not in (None, 443):
        raise ValueError("Apenas a porta HTTPS padrão é permitida.")
    host = hostname.rstrip(".").lower()
    if not host:
        raise ValueError("Nome de host inválido.")
    try:
        address = ipaddress.ip_address(host)
    except ValueError as exc:
        try:
            ascii_host = host.encode("idna").decode("ascii")
        except UnicodeError as err:
            raise ValueError("Nome de host inválido.") from err
        # Comparar após o IDNA: "。" e letras de largura total viram ASCII.
        if ascii_host == "localhost" or ascii_host.endswith(RESERVED_SUFFIXES):
            raise ValueError("Hosts locais ou reservados não são permitidos.") from exc
        labels = ascii_host.split(".")
        label_pattern = re.compile(r"^[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?$")
        ipv4_component = re.compile(r"^(?:[0-9]+|0x[0-9a-f]+)$")
        noncanonical_ipv4 = len(labels) <= 4 and all(
            ipv4_component.fullmatch(label) for label in labels
        )
        if len(labels) < 2 or any(not label_pattern.fullmatch(label) for label in labels) or noncanonical_ipv4:
            raise ValueError("Nome de host inválido ou IP não canônico.") from exc
    else:
        if not address.is_global or address.is_multicast or address in NAT64:
            raise ValueError("Endereços IP privados ou reservados não são permitidos.")


@dataclass
class Opportunity:
    title: str
    description: str
    budget: float | None = None
    currency: str = "BRL"
    deadline_days: int | None = None
    required_skills: list[str] = field(default_factory=list)
    source_url: str | None = None
    estimated_hours: float | None = None

    def __post_init__(self):
        skills = self.required_skills if isinstance(self.required_skills, list) else []
        for value in (self.title, self.description, self.source_url, *skills):
            if isinstance(value, str) and any("\ud800" <= char <= "\udfff" for char in value):
                raise ValueError("Texto contém caracteres Unicode inválidos.")
        if not isinstance(self.title, str) or not self.title.strip() or len(self.title) > 500:
            raise ValueError("Título deve ser texto não vazio com até 500 caracteres.")
        if not isinstance(self.description, str) or len(self.description) > 20000:
            raise ValueError("Descrição deve ter até 20000 caracteres.")
        if self.budget is not None and (
            isinstance(self.budget, bool) or not isinstance(self.budget, (int, float))
            or not 0 <= self.budget <= MAX_BUDGET
        ):
            raise ValueError("Orçamento deve ser numérico, entre 0 e 1 trilhão.")
        if not isinstance(self.currency, str) or not re.fullmatch(r"[A-Z]{3}", self.currency):
            raise ValueError("Moeda deve ser código ISO de três letras maiúsculas.")
        if self.deadline_days is not None and (
            isinstance(self.deadline_days, bool) or not isinstance(self.deadline_days, int)
            or self.deadline_days <= 0
        ):
            raise ValueError("Prazo deve ser inteiro positivo.")
        if self.estimated_hours is not None and (
            isinstance(self.estimated_hours, bool)
            or not isinstance(self.estimated_hours, (int, float))
            or not 0 < self.estimated_hours <= 10000
        ):
            raise ValueError("Horas estimadas devem ser número entre 0 e 10000.")
        if not isinstance(self.required_skills, list) or len(self.required_skills) > 100:
            raise ValueError("Competências devem ser lista com até 100 itens.")
        if any(not isinstance(s, str) or not s.strip() or len(s) > 100 for s in self.required_skills):
            raise ValueError("Cada competência deve ser texto não vazio com até 100 caracteres.")
        if self.source_url is not None:
            if not isinstance(self.source_url, str) or len(self.source_url) > 2048:
                raise ValueError("URL de origem deve ter até 2048 caracteres.")
            _validate_public_https_url(self.source_url)


@dataclass
class Assessment:
    score: int
    fit: str
    reasons: list[str]
    cautions: list[str]
    recommendation: str
    breakdown: dict[str, int] = field(default_factory=dict)
    matched_areas: list[str] = field(default_factory=list)
    suggested_price: float | None = None
    blocked: bool = False
