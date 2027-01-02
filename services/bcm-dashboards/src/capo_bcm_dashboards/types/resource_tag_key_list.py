"""Generated from Smithy shape ``com.amazonaws.bcmdashboards#ResourceTagKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bcm_dashboards.types.resource_tag_key

ResourceTagKeyList: TypeAlias = list[
    "capo_bcm_dashboards.types.resource_tag_key.ResourceTagKey"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ResourceTagKeyList) -> list:
    return list(value)
