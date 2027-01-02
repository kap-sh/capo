"""Generated from Smithy shape ``com.amazonaws.chimesdkmediapipelines#CategoryNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_chime_sdk_media_pipelines.types.category_name

CategoryNameList: TypeAlias = list[
    "capo_chime_sdk_media_pipelines.types.category_name.CategoryName"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CategoryNameList) -> list:
    return list(value)


def _deserialize_json(data: list) -> CategoryNameList:
    return [item for item in data if item is not None]
