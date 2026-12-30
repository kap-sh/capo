"""Generated from Smithy shape ``com.amazonaws.cloudformation#TemplateFormat``."""

from typing import Literal, TypeAlias

TemplateFormat: TypeAlias = Literal[
    "JSON",
    "YAML",
]


# --- awsQuery ser/de ---
def to_query_text(value: TemplateFormat) -> str:
    return value


def serialize_query(
    value: TemplateFormat, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))
