"""Generated from Smithy shape ``com.amazonaws.kiroadmin#AssignmentSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kiro_admin.types.assignment_summary

AssignmentSummaryList: TypeAlias = list[
    "capo_kiro_admin.types.assignment_summary.AssignmentSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> AssignmentSummaryList:
    import capo_kiro_admin.types.assignment_summary

    out: AssignmentSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kiro_admin.types.assignment_summary._deserialize_aws_json_1_0(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AssignmentSummaryList:
    import capo_kiro_admin.types.assignment_summary

    out: AssignmentSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kiro_admin.types.assignment_summary._deserialize_cbor(item))
    return out
