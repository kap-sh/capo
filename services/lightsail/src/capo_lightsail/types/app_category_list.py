"""Generated from Smithy shape ``com.amazonaws.lightsail#AppCategoryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.app_category

AppCategoryList: TypeAlias = list["capo_lightsail.types.app_category.AppCategory"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AppCategoryList:
    import capo_lightsail.types.app_category

    out: AppCategoryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lightsail.types.app_category._deserialize_aws_json_1_1(item))
    return out
