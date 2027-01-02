"""Generated from Smithy shape ``com.amazonaws.configservice#Results``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.string

Results: TypeAlias = list["capo_config_service.types.string.String"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Results:
    return [item for item in data if item is not None]
