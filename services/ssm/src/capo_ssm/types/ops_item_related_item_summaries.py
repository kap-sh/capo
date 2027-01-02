"""Generated from Smithy shape ``com.amazonaws.ssm#OpsItemRelatedItemSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.ops_item_related_item_summary

OpsItemRelatedItemSummaries: TypeAlias = list[
    "capo_ssm.types.ops_item_related_item_summary.OpsItemRelatedItemSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> OpsItemRelatedItemSummaries:
    import capo_ssm.types.ops_item_related_item_summary

    out: OpsItemRelatedItemSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ssm.types.ops_item_related_item_summary._deserialize_aws_json_1_1(item)
        )
    return out
