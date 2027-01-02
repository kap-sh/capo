"""Generated from Smithy shape ``com.amazonaws.applicationautoscaling#ResourceIdsMaxLen1600``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_auto_scaling.types.resource_id_max_len1600

ResourceIdsMaxLen1600: TypeAlias = list[
    "capo_application_auto_scaling.types.resource_id_max_len1600.ResourceIdMaxLen1600"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ResourceIdsMaxLen1600) -> list:
    return list(value)
