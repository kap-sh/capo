"""Generated from Smithy shape ``com.amazonaws.iotthingsgraph#FlowTemplateFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotthingsgraph.types.flow_template_filter

FlowTemplateFilters: TypeAlias = list[
    "capo_iotthingsgraph.types.flow_template_filter.FlowTemplateFilter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FlowTemplateFilters) -> list:
    import capo_iotthingsgraph.types.flow_template_filter

    out: list = []
    for item in value:
        out.append(
            capo_iotthingsgraph.types.flow_template_filter._serialize_aws_json_1_1(item)
        )
    return out
