"""Generated from Smithy shape ``com.amazonaws.iotthingsgraph#EntityFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotthingsgraph.types.entity_filter

EntityFilters: TypeAlias = list["capo_iotthingsgraph.types.entity_filter.EntityFilter"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EntityFilters) -> list:
    import capo_iotthingsgraph.types.entity_filter

    out: list = []
    for item in value:
        out.append(
            capo_iotthingsgraph.types.entity_filter._serialize_aws_json_1_1(item)
        )
    return out
