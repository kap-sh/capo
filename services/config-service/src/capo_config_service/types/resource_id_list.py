"""Generated from Smithy shape ``com.amazonaws.configservice#ResourceIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.resource_id

ResourceIdList: TypeAlias = list["capo_config_service.types.resource_id.ResourceId"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ResourceIdList) -> list:
    return list(value)
