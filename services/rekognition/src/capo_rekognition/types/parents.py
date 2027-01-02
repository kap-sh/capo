"""Generated from Smithy shape ``com.amazonaws.rekognition#Parents``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.parent

Parents: TypeAlias = list["capo_rekognition.types.parent.Parent"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Parents:
    import capo_rekognition.types.parent

    out: Parents = []
    for item in data:
        if item is None:
            continue
        out.append(capo_rekognition.types.parent._deserialize_aws_json_1_1(item))
    return out
