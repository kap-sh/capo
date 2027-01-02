"""Generated from Smithy shape ``com.amazonaws.transfer#AddressAllocationIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transfer.types.address_allocation_id

AddressAllocationIds: TypeAlias = list[
    "capo_transfer.types.address_allocation_id.AddressAllocationId"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AddressAllocationIds) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> AddressAllocationIds:
    return [item for item in data if item is not None]
