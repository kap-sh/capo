"""Generated from Smithy shape ``com.amazonaws.rekognition#Reasons``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.reason

Reasons: TypeAlias = list["capo_rekognition.types.reason.Reason"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Reasons:
    import capo_rekognition.types.reason

    out: Reasons = []
    for item in data:
        if item is None:
            continue
        out.append(capo_rekognition.types.reason._deserialize_aws_json_1_1(item))
    return out
