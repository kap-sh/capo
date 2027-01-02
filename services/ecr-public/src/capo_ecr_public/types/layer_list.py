"""Generated from Smithy shape ``com.amazonaws.ecrpublic#LayerList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecr_public.types.layer

LayerList: TypeAlias = list["capo_ecr_public.types.layer.Layer"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> LayerList:
    import capo_ecr_public.types.layer

    out: LayerList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ecr_public.types.layer._deserialize_aws_json_1_1(item))
    return out
