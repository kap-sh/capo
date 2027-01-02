"""Generated from Smithy shape ``com.amazonaws.rekognition#Instances``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.instance

Instances: TypeAlias = list["capo_rekognition.types.instance.Instance"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Instances:
    import capo_rekognition.types.instance

    out: Instances = []
    for item in data:
        if item is None:
            continue
        out.append(capo_rekognition.types.instance._deserialize_aws_json_1_1(item))
    return out
