"""Generated from Smithy shape ``com.amazonaws.quicksight#CategoryValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.category_value

CategoryValueList: TypeAlias = list[
    "capo_quicksight.types.category_value.CategoryValue"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CategoryValueList) -> list:
    return list(value)


def _deserialize_json(data: list) -> CategoryValueList:
    return [item for item in data if item is not None]
