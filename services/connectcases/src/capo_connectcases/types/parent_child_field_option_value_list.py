"""Generated from Smithy shape ``com.amazonaws.connectcases#ParentChildFieldOptionValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connectcases.types.parent_child_field_option_value

ParentChildFieldOptionValueList: TypeAlias = list[
    "capo_connectcases.types.parent_child_field_option_value.ParentChildFieldOptionValue"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ParentChildFieldOptionValueList) -> list:
    return list(value)


def _deserialize_json(data: list) -> ParentChildFieldOptionValueList:
    return [item for item in data if item is not None]
