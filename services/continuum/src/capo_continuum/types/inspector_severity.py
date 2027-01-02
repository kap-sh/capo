"""Generated from Smithy shape ``com.amazonaws.continuum#InspectorSeverity``."""

from typing import Literal, TypeAlias, cast

"""<p>An Amazon Inspector severity. UNTRIAGED is valid only with EQUALS and IN; it is rejected with AT_LEAST and NOT_EQUALS.</p>"""
InspectorSeverity: TypeAlias = Literal[
    "LOW",
    "MEDIUM",
    "HIGH",
    "CRITICAL",
    "UNTRIAGED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: InspectorSeverity) -> str:
    return value


def _deserialize_json(data: str) -> InspectorSeverity:
    return cast(InspectorSeverity, data)
