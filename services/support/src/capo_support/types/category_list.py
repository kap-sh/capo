"""Generated from Smithy shape ``com.amazonaws.support#CategoryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_support.types.category

CategoryList: TypeAlias = list["capo_support.types.category.Category"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CategoryList:
    import capo_support.types.category

    out: CategoryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_support.types.category._deserialize_aws_json_1_1(item))
    return out
