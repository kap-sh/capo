"""Generated from Smithy shape ``com.amazonaws.iotthingsgraph#Urns``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotthingsgraph.types.urn

Urns: TypeAlias = list["capo_iotthingsgraph.types.urn.Urn"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Urns) -> list:
    return list(value)
