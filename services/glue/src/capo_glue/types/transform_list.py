"""Generated from Smithy shape ``com.amazonaws.glue#TransformList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.ml_transform

TransformList: TypeAlias = list["capo_glue.types.ml_transform.MLTransform"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TransformList:
    import capo_glue.types.ml_transform

    out: TransformList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.ml_transform._deserialize_aws_json_1_1(item))
    return out
