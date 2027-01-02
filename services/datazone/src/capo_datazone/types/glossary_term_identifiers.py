"""Generated from Smithy shape ``com.amazonaws.datazone#GlossaryTermIdentifiers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.glossary_term_id

GlossaryTermIdentifiers: TypeAlias = list[
    "capo_datazone.types.glossary_term_id.GlossaryTermId"
]


# --- restJson1 ser/de ---
def _serialize_json(value: GlossaryTermIdentifiers) -> list:
    return list(value)


def _deserialize_json(data: list) -> GlossaryTermIdentifiers:
    return [item for item in data if item is not None]
