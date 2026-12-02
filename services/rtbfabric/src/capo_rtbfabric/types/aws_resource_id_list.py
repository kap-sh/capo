"""Generated from Smithy shape ``com.amazonaws.rtbfabric#AwsResourceIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rtbfabric.types.aws_resource_id

AwsResourceIdList: TypeAlias = list[
    "capo_rtbfabric.types.aws_resource_id.AwsResourceId"
]


# --- restJson1 ser/de ---
def serialize_json(value: AwsResourceIdList) -> list:
    return list(value)


def deserialize_json(data: list) -> AwsResourceIdList:
    return [item for item in data if item is not None]
