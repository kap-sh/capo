"""Generated from Smithy shape ``com.amazonaws.lakeformation#AnalyzeAccessGroupList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lakeformation.types.value_string

AnalyzeAccessGroupList: TypeAlias = list[
    "capo_lakeformation.types.value_string.ValueString"
]


# --- restJson1 ser/de ---
def serialize_json(value: AnalyzeAccessGroupList) -> list:
    return list(value)


def deserialize_json(data: list) -> AnalyzeAccessGroupList:
    return [item for item in data if item is not None]
