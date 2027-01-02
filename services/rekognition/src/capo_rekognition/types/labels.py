"""Generated from Smithy shape ``com.amazonaws.rekognition#Labels``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.label

Labels: TypeAlias = list["capo_rekognition.types.label.Label"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Labels:
    import capo_rekognition.types.label

    out: Labels = []
    for item in data:
        if item is None:
            continue
        out.append(capo_rekognition.types.label._deserialize_aws_json_1_1(item))
    return out
