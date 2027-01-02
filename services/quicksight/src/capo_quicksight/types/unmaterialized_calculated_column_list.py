"""Generated from Smithy shape ``com.amazonaws.quicksight#UnmaterializedCalculatedColumnList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.unmaterialized_calculated_column

UnmaterializedCalculatedColumnList: TypeAlias = list[
    "capo_quicksight.types.unmaterialized_calculated_column.UnmaterializedCalculatedColumn"
]


# --- restJson1 ser/de ---
def _serialize_json(value: UnmaterializedCalculatedColumnList) -> list:
    import capo_quicksight.types.unmaterialized_calculated_column

    out: list = []
    for item in value:
        out.append(
            capo_quicksight.types.unmaterialized_calculated_column._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> UnmaterializedCalculatedColumnList:
    import capo_quicksight.types.unmaterialized_calculated_column

    out: UnmaterializedCalculatedColumnList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.unmaterialized_calculated_column._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: UnmaterializedCalculatedColumnList) -> list[Any]:
    import capo_quicksight.types.unmaterialized_calculated_column

    return [
        capo_quicksight.types.unmaterialized_calculated_column._redact_sensitive(item)
        for item in value
    ]
