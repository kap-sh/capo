"""Generated from Smithy shape ``com.amazonaws.iotthingsgraph#SystemInstanceFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotthingsgraph.types.system_instance_filter

SystemInstanceFilters: TypeAlias = list[
    "capo_iotthingsgraph.types.system_instance_filter.SystemInstanceFilter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SystemInstanceFilters) -> list:
    import capo_iotthingsgraph.types.system_instance_filter

    out: list = []
    for item in value:
        out.append(
            capo_iotthingsgraph.types.system_instance_filter._serialize_aws_json_1_1(
                item
            )
        )
    return out
