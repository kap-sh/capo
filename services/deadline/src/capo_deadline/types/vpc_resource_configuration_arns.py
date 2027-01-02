"""Generated from Smithy shape ``com.amazonaws.deadline#VpcResourceConfigurationArns``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.vpc_resource_configuration_arn

VpcResourceConfigurationArns: TypeAlias = list[
    "capo_deadline.types.vpc_resource_configuration_arn.VpcResourceConfigurationArn"
]


# --- restJson1 ser/de ---
def _serialize_json(value: VpcResourceConfigurationArns) -> list:
    return list(value)


def _deserialize_json(data: list) -> VpcResourceConfigurationArns:
    return [item for item in data if item is not None]
