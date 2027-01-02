"""Generated from Smithy shape ``com.amazonaws.quicksight#TableUnaggregatedFieldList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.unaggregated_field

TableUnaggregatedFieldList: TypeAlias = list[
    "capo_quicksight.types.unaggregated_field.UnaggregatedField"
]


# --- restJson1 ser/de ---
def _serialize_json(value: TableUnaggregatedFieldList) -> list:
    import capo_quicksight.types.unaggregated_field

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.unaggregated_field._serialize_json(item))
    return out


def _deserialize_json(data: list) -> TableUnaggregatedFieldList:
    import capo_quicksight.types.unaggregated_field

    out: TableUnaggregatedFieldList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.unaggregated_field._deserialize_json(item))
    return out


def _redact_sensitive(value: TableUnaggregatedFieldList) -> list[Any]:
    import capo_quicksight.types.unaggregated_field

    return [
        capo_quicksight.types.unaggregated_field._redact_sensitive(item)
        for item in value
    ]
