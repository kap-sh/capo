"""Generated from Smithy shape ``com.amazonaws.transfer#SubnetIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transfer.types.subnet_id

SubnetIds: TypeAlias = list["capo_transfer.types.subnet_id.SubnetId"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SubnetIds) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> SubnetIds:
    return [item for item in data if item is not None]
