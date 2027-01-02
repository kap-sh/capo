"""Generated from Smithy shape ``com.amazonaws.iotthingsgraph#SystemInstanceSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotthingsgraph.types.system_instance_summary

SystemInstanceSummaries: TypeAlias = list[
    "capo_iotthingsgraph.types.system_instance_summary.SystemInstanceSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SystemInstanceSummaries:
    import capo_iotthingsgraph.types.system_instance_summary

    out: SystemInstanceSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iotthingsgraph.types.system_instance_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
