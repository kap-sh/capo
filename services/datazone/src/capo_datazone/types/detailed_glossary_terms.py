"""Generated from Smithy shape ``com.amazonaws.datazone#DetailedGlossaryTerms``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.detailed_glossary_term

DetailedGlossaryTerms: TypeAlias = list[
    "capo_datazone.types.detailed_glossary_term.DetailedGlossaryTerm"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DetailedGlossaryTerms:
    import capo_datazone.types.detailed_glossary_term

    out: DetailedGlossaryTerms = []
    for item in data:
        if item is None:
            continue
        out.append(capo_datazone.types.detailed_glossary_term._deserialize_json(item))
    return out


def _redact_sensitive(value: DetailedGlossaryTerms) -> list[Any]:
    import capo_datazone.types.detailed_glossary_term

    return [
        capo_datazone.types.detailed_glossary_term._redact_sensitive(item)
        for item in value
    ]
