"""Generated from Smithy shape ``com.amazonaws.applicationdiscoveryservice#TagFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_discovery_service.types.tag_filter

TagFilters: TypeAlias = list[
    "capo_application_discovery_service.types.tag_filter.TagFilter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TagFilters) -> list:
    import capo_application_discovery_service.types.tag_filter

    out: list = []
    for item in value:
        out.append(
            capo_application_discovery_service.types.tag_filter._serialize_aws_json_1_1(
                item
            )
        )
    return out
