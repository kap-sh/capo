"""Generated from Smithy shape ``com.amazonaws.ecrpublic#RegistryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecr_public.types.registry

RegistryList: TypeAlias = list["capo_ecr_public.types.registry.Registry"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RegistryList:
    import capo_ecr_public.types.registry

    out: RegistryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ecr_public.types.registry._deserialize_aws_json_1_1(item))
    return out
