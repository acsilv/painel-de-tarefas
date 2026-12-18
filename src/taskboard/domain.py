"""Regras de negócio das tarefas."""
from dataclasses import dataclass

STATES = ("A fazer", "Em progresso", "Concluído")
PRIORITIES = ("Normal", "Alta", "Crítica")


@dataclass(frozen=True)
class Task:
    id: int
    title: str
    description: str
    state: str
    priority: str = "Normal"


def validate(title: str, description: str, state: str) -> tuple[str, str, str]:
    """Normaliza campos e impede registros inválidos."""
    title, description = title.strip(), description.strip()
    if not title or len(title) > 120:
        raise ValueError("O título deve ter de 1 a 120 caracteres.")
    if len(description) > 1000:
        raise ValueError("A descrição deve ter até 1000 caracteres.")
    if state not in STATES:
        raise ValueError("Estado inválido.")
    return title, description, state


def validate_priority(priority: str) -> str:
    if priority not in PRIORITIES:
        raise ValueError("Prioridade inválida.")
    return priority
