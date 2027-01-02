"""Generated from Smithy shape ``com.amazonaws.coda#LinkedAccountSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_coda.types.linked_account_summary

LinkedAccountSummaryList: TypeAlias = list[
    "capo_coda.types.linked_account_summary.LinkedAccountSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> LinkedAccountSummaryList:
    import capo_coda.types.linked_account_summary

    out: LinkedAccountSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_coda.types.linked_account_summary._deserialize_aws_json_1_0(item)
        )
    return out
