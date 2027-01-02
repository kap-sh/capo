"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#SubnetIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_redshift_serverless.types.subnet_id

SubnetIdList: TypeAlias = list["capo_redshift_serverless.types.subnet_id.SubnetId"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SubnetIdList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> SubnetIdList:
    return [item for item in data if item is not None]
