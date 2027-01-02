"""Generated from Smithy shape ``com.amazonaws.cloud9#EnvironmentIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloud9.types.environment_id

EnvironmentIdList: TypeAlias = list["capo_cloud9.types.environment_id.EnvironmentId"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> EnvironmentIdList:
    return [item for item in data if item is not None]
