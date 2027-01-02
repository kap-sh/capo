"""Generated from Smithy shape ``com.amazonaws.quicksight#CellValueSynonyms``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.cell_value_synonym

CellValueSynonyms: TypeAlias = list[
    "capo_quicksight.types.cell_value_synonym.CellValueSynonym"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CellValueSynonyms) -> list:
    import capo_quicksight.types.cell_value_synonym

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.cell_value_synonym._serialize_json(item))
    return out


def _deserialize_json(data: list) -> CellValueSynonyms:
    import capo_quicksight.types.cell_value_synonym

    out: CellValueSynonyms = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.cell_value_synonym._deserialize_json(item))
    return out


def _redact_sensitive(value: CellValueSynonyms) -> list[Any]:
    import capo_quicksight.types.cell_value_synonym

    return [
        capo_quicksight.types.cell_value_synonym._redact_sensitive(item)
        for item in value
    ]
