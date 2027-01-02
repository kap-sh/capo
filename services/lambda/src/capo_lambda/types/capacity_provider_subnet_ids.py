"""Generated from Smithy shape ``com.amazonaws.lambda#CapacityProviderSubnetIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lambda.types.subnet_id

CapacityProviderSubnetIds: TypeAlias = list["capo_lambda.types.subnet_id.SubnetId"]


# --- restJson1 ser/de ---
def _serialize_json(value: CapacityProviderSubnetIds) -> list:
    return list(value)


def _deserialize_json(data: list) -> CapacityProviderSubnetIds:
    return [item for item in data if item is not None]
