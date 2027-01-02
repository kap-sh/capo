"""Generated from Smithy shape ``com.amazonaws.mwaaserverless#TaskInstanceIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mwaa_serverless.types.id_string

TaskInstanceIds: TypeAlias = list["capo_mwaa_serverless.types.id_string.IdString"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> TaskInstanceIds:
    return [item for item in data if item is not None]
