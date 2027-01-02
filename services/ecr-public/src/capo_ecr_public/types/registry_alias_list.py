"""Generated from Smithy shape ``com.amazonaws.ecrpublic#RegistryAliasList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecr_public.types.registry_alias

RegistryAliasList: TypeAlias = list[
    "capo_ecr_public.types.registry_alias.RegistryAlias"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RegistryAliasList:
    import capo_ecr_public.types.registry_alias

    out: RegistryAliasList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ecr_public.types.registry_alias._deserialize_aws_json_1_1(item))
    return out
