"""Generated from Smithy shape ``com.amazonaws.fms#PolicySummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fms.types.policy_summary

PolicySummaryList: TypeAlias = list["capo_fms.types.policy_summary.PolicySummary"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PolicySummaryList:
    import capo_fms.types.policy_summary

    out: PolicySummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_fms.types.policy_summary._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> PolicySummaryList:
    import capo_fms.types.policy_summary

    out: PolicySummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_fms.types.policy_summary._deserialize_cbor(item))
    return out
