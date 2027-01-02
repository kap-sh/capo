"""Generated from Smithy shape ``com.amazonaws.workdocs#SearchContentCategoryTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workdocs.types.content_category_type

SearchContentCategoryTypeList: TypeAlias = list[
    "capo_workdocs.types.content_category_type.ContentCategoryType"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SearchContentCategoryTypeList) -> list:
    import capo_workdocs.types.content_category_type

    out: list = []
    for item in value:
        out.append(capo_workdocs.types.content_category_type._serialize_json(item))
    return out
