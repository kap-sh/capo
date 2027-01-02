"""Generated from Smithy shape ``com.amazonaws.rekognition#LabelAliases``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.label_alias

LabelAliases: TypeAlias = list["capo_rekognition.types.label_alias.LabelAlias"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> LabelAliases:
    import capo_rekognition.types.label_alias

    out: LabelAliases = []
    for item in data:
        if item is None:
            continue
        out.append(capo_rekognition.types.label_alias._deserialize_aws_json_1_1(item))
    return out
