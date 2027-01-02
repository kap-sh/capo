"""Generated from Smithy shape ``com.amazonaws.ecrpublic#LayerFailureList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecr_public.types.layer_failure

LayerFailureList: TypeAlias = list["capo_ecr_public.types.layer_failure.LayerFailure"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> LayerFailureList:
    import capo_ecr_public.types.layer_failure

    out: LayerFailureList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ecr_public.types.layer_failure._deserialize_aws_json_1_1(item))
    return out
