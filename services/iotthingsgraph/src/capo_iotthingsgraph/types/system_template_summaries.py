"""Generated from Smithy shape ``com.amazonaws.iotthingsgraph#SystemTemplateSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotthingsgraph.types.system_template_summary

SystemTemplateSummaries: TypeAlias = list[
    "capo_iotthingsgraph.types.system_template_summary.SystemTemplateSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SystemTemplateSummaries:
    import capo_iotthingsgraph.types.system_template_summary

    out: SystemTemplateSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iotthingsgraph.types.system_template_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
