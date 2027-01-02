"""Generated from Smithy shape ``com.amazonaws.codepipeline#ApprovalResult``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codepipeline.types.approval_status
    import capo_codepipeline.types.approval_summary


class ApprovalResult(TypedDict, closed=True):
    summary: "capo_codepipeline.types.approval_summary.ApprovalSummary"
    """<p>The summary of the current status of the approval request.</p>"""
    status: "capo_codepipeline.types.approval_status.ApprovalStatus"
    """<p>The response submitted by a reviewer assigned to an approval action request.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ApprovalResult) -> dict:
    out: dict = {}
    out["summary"] = value["summary"]
    import capo_codepipeline.types.approval_status

    out["status"] = capo_codepipeline.types.approval_status._serialize_aws_json_1_1(
        value["status"]
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ApprovalResult) -> dict:
    out: dict = {}
    out["summary"] = value["summary"]
    import capo_codepipeline.types.approval_status

    out["status"] = capo_codepipeline.types.approval_status._serialize_cbor(
        value["status"]
    )
    return out
