"""Generated from Smithy shape ``com.amazonaws.quicksight#OutputColumnNameOverrideList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.output_column_name_override

OutputColumnNameOverrideList: TypeAlias = list[
    "capo_quicksight.types.output_column_name_override.OutputColumnNameOverride"
]


# --- restJson1 ser/de ---
def _serialize_json(value: OutputColumnNameOverrideList) -> list:
    import capo_quicksight.types.output_column_name_override

    out: list = []
    for item in value:
        out.append(
            capo_quicksight.types.output_column_name_override._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> OutputColumnNameOverrideList:
    import capo_quicksight.types.output_column_name_override

    out: OutputColumnNameOverrideList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.output_column_name_override._deserialize_json(item)
        )
    return out
