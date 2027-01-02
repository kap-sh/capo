"""Generated from Smithy shape ``com.amazonaws.quicksight#ColumnConfigurationList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.column_configuration

ColumnConfigurationList: TypeAlias = list[
    "capo_quicksight.types.column_configuration.ColumnConfiguration"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ColumnConfigurationList) -> list:
    import capo_quicksight.types.column_configuration

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.column_configuration._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ColumnConfigurationList:
    import capo_quicksight.types.column_configuration

    out: ColumnConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.column_configuration._deserialize_json(item))
    return out


def _redact_sensitive(value: ColumnConfigurationList) -> list[Any]:
    import capo_quicksight.types.column_configuration

    return [
        capo_quicksight.types.column_configuration._redact_sensitive(item)
        for item in value
    ]
