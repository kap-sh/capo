"""Generated from Smithy shape ``com.amazonaws.rekognition#LabelCategories``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.label_category

LabelCategories: TypeAlias = list["capo_rekognition.types.label_category.LabelCategory"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> LabelCategories:
    import capo_rekognition.types.label_category

    out: LabelCategories = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_rekognition.types.label_category._deserialize_aws_json_1_1(item)
        )
    return out
