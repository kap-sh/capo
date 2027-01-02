"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#ConnectionSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_account.types.connection_summary

ConnectionSummaryList: TypeAlias = list[
    "capo_partnercentral_account.types.connection_summary.ConnectionSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ConnectionSummaryList:
    import capo_partnercentral_account.types.connection_summary

    out: ConnectionSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_account.types.connection_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out
