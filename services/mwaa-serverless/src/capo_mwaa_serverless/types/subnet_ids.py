"""Generated from Smithy shape ``com.amazonaws.mwaaserverless#SubnetIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mwaa_serverless.types.subnet_string

SubnetIds: TypeAlias = list["capo_mwaa_serverless.types.subnet_string.SubnetString"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: SubnetIds) -> list:
    return list(value)


def _deserialize_aws_json_1_0(data: list) -> SubnetIds:
    return [item for item in data if item is not None]
