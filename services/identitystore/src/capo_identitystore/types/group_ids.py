"""Generated from Smithy shape ``com.amazonaws.identitystore#GroupIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_identitystore.types.resource_id

GroupIds: TypeAlias = list["capo_identitystore.types.resource_id.ResourceId"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GroupIds) -> list:
    return list(value)
