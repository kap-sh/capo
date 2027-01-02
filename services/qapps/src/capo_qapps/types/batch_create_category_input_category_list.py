"""Generated from Smithy shape ``com.amazonaws.qapps#BatchCreateCategoryInputCategoryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qapps.types.batch_create_category_input_category

BatchCreateCategoryInputCategoryList: TypeAlias = list[
    "capo_qapps.types.batch_create_category_input_category.BatchCreateCategoryInputCategory"
]


# --- restJson1 ser/de ---
def _serialize_json(value: BatchCreateCategoryInputCategoryList) -> list:
    import capo_qapps.types.batch_create_category_input_category

    out: list = []
    for item in value:
        out.append(
            capo_qapps.types.batch_create_category_input_category._serialize_json(item)
        )
    return out
