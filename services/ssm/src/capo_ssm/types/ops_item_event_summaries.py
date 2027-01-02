"""Generated from Smithy shape ``com.amazonaws.ssm#OpsItemEventSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.ops_item_event_summary

OpsItemEventSummaries: TypeAlias = list[
    "capo_ssm.types.ops_item_event_summary.OpsItemEventSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> OpsItemEventSummaries:
    import capo_ssm.types.ops_item_event_summary

    out: OpsItemEventSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ssm.types.ops_item_event_summary._deserialize_aws_json_1_1(item)
        )
    return out
