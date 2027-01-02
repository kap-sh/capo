"""Generated from Smithy shape ``com.amazonaws.quicksight#DataSetIdentifierDeclarationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.data_set_identifier_declaration

DataSetIdentifierDeclarationList: TypeAlias = list[
    "capo_quicksight.types.data_set_identifier_declaration.DataSetIdentifierDeclaration"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DataSetIdentifierDeclarationList) -> list:
    import capo_quicksight.types.data_set_identifier_declaration

    out: list = []
    for item in value:
        out.append(
            capo_quicksight.types.data_set_identifier_declaration._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> DataSetIdentifierDeclarationList:
    import capo_quicksight.types.data_set_identifier_declaration

    out: DataSetIdentifierDeclarationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.data_set_identifier_declaration._deserialize_json(
                item
            )
        )
    return out
