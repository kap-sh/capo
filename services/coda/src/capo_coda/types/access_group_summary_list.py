"""Generated from Smithy shape ``com.amazonaws.coda#AccessGroupSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_coda.types.access_group_summary

AccessGroupSummaryList: TypeAlias = list[
    "capo_coda.types.access_group_summary.AccessGroupSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> AccessGroupSummaryList:
    import capo_coda.types.access_group_summary

    out: AccessGroupSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_coda.types.access_group_summary._deserialize_aws_json_1_0(item))
    return out
