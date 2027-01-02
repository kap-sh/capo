"""Generated from Smithy shape ``com.amazonaws.iotthingsgraph#FlowTemplateSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotthingsgraph.types.flow_template_summary

FlowTemplateSummaries: TypeAlias = list[
    "capo_iotthingsgraph.types.flow_template_summary.FlowTemplateSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> FlowTemplateSummaries:
    import capo_iotthingsgraph.types.flow_template_summary

    out: FlowTemplateSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iotthingsgraph.types.flow_template_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
