"""Generated from Smithy shape ``com.amazonaws.devicefarm#SubnetIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_device_farm.types.non_empty_string

SubnetIds: TypeAlias = list["capo_device_farm.types.non_empty_string.NonEmptyString"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SubnetIds) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> SubnetIds:
    return [item for item in data if item is not None]
