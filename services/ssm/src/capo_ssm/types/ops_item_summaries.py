"""Generated from Smithy shape ``com.amazonaws.ssm#OpsItemSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.ops_item_summary

OpsItemSummaries: TypeAlias = list["capo_ssm.types.ops_item_summary.OpsItemSummary"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> OpsItemSummaries:
    import capo_ssm.types.ops_item_summary

    out: OpsItemSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ssm.types.ops_item_summary._deserialize_aws_json_1_1(item))
    return out
