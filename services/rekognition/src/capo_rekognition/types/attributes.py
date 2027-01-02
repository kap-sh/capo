"""Generated from Smithy shape ``com.amazonaws.rekognition#Attributes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.attribute

Attributes: TypeAlias = list["capo_rekognition.types.attribute.Attribute"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Attributes) -> list:
    import capo_rekognition.types.attribute

    out: list = []
    for item in value:
        out.append(capo_rekognition.types.attribute._serialize_aws_json_1_1(item))
    return out
