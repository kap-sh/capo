"""Generated from Smithy shape ``com.amazonaws.rekognition#CustomLabels``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.custom_label

CustomLabels: TypeAlias = list["capo_rekognition.types.custom_label.CustomLabel"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CustomLabels:
    import capo_rekognition.types.custom_label

    out: CustomLabels = []
    for item in data:
        if item is None:
            continue
        out.append(capo_rekognition.types.custom_label._deserialize_aws_json_1_1(item))
    return out
