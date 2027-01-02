"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#SubnetIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearchserverless.types.subnet_id

SubnetIds: TypeAlias = list["capo_opensearchserverless.types.subnet_id.SubnetId"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: SubnetIds) -> list:
    return list(value)


def _deserialize_aws_json_1_0(data: list) -> SubnetIds:
    return [item for item in data if item is not None]
