"""Generated from Smithy shape ``com.amazonaws.fms#AdminAccountSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fms.types.admin_account_summary

AdminAccountSummaryList: TypeAlias = list[
    "capo_fms.types.admin_account_summary.AdminAccountSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AdminAccountSummaryList:
    import capo_fms.types.admin_account_summary

    out: AdminAccountSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_fms.types.admin_account_summary._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AdminAccountSummaryList:
    import capo_fms.types.admin_account_summary

    out: AdminAccountSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_fms.types.admin_account_summary._deserialize_cbor(item))
    return out
