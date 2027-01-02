"""Generated from Smithy shape ``com.amazonaws.kms#ResourceOwnersList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kms.types.resource_owner_type

ResourceOwnersList: TypeAlias = list[
    "capo_kms.types.resource_owner_type.ResourceOwnerType"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ResourceOwnersList) -> list:
    import capo_kms.types.resource_owner_type

    out: list = []
    for item in value:
        out.append(capo_kms.types.resource_owner_type._serialize_aws_json_1_1(item))
    return out
