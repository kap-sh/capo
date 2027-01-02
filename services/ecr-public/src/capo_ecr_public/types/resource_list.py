"""Generated from Smithy shape ``com.amazonaws.ecrpublic#ResourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecr_public.types.resource

ResourceList: TypeAlias = list["capo_ecr_public.types.resource.Resource"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ResourceList:
    import capo_ecr_public.types.resource

    out: ResourceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ecr_public.types.resource._deserialize_aws_json_1_1(item))
    return out
