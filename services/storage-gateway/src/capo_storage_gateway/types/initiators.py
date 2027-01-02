"""Generated from Smithy shape ``com.amazonaws.storagegateway#Initiators``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_storage_gateway.types.initiator

Initiators: TypeAlias = list["capo_storage_gateway.types.initiator.Initiator"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Initiators:
    return [item for item in data if item is not None]
