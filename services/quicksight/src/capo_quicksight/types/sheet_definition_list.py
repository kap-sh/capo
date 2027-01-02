"""Generated from Smithy shape ``com.amazonaws.quicksight#SheetDefinitionList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.sheet_definition

SheetDefinitionList: TypeAlias = list[
    "capo_quicksight.types.sheet_definition.SheetDefinition"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SheetDefinitionList) -> list:
    import capo_quicksight.types.sheet_definition

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.sheet_definition._serialize_json(item))
    return out


def _deserialize_json(data: list) -> SheetDefinitionList:
    import capo_quicksight.types.sheet_definition

    out: SheetDefinitionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.sheet_definition._deserialize_json(item))
    return out


def _redact_sensitive(value: SheetDefinitionList) -> list[Any]:
    import capo_quicksight.types.sheet_definition

    return [
        capo_quicksight.types.sheet_definition._redact_sensitive(item) for item in value
    ]
