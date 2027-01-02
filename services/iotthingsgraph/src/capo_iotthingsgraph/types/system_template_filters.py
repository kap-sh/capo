"""Generated from Smithy shape ``com.amazonaws.iotthingsgraph#SystemTemplateFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotthingsgraph.types.system_template_filter

SystemTemplateFilters: TypeAlias = list[
    "capo_iotthingsgraph.types.system_template_filter.SystemTemplateFilter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SystemTemplateFilters) -> list:
    import capo_iotthingsgraph.types.system_template_filter

    out: list = []
    for item in value:
        out.append(
            capo_iotthingsgraph.types.system_template_filter._serialize_aws_json_1_1(
                item
            )
        )
    return out
