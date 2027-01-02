"""Generated from Smithy shape ``com.amazonaws.codecommit#ApprovalStateChangedEventMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.approval_state
    import capo_codecommit.types.revision_id


class ApprovalStateChangedEventMetadata(TypedDict, closed=True):
    revision_id: NotRequired["capo_codecommit.types.revision_id.RevisionId"]
    """<p>The revision ID of the pull request when the approval state changed.</p>"""
    approval_status: NotRequired["capo_codecommit.types.approval_state.ApprovalState"]
    """<p>The approval status for the pull request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ApprovalStateChangedEventMetadata:
    out: ApprovalStateChangedEventMetadata = {}  # type: ignore[typeddict-item]
    if data.get("revisionId") is not None:
        out["revision_id"] = data["revisionId"]
    if data.get("approvalStatus") is not None:
        import capo_codecommit.types.approval_state

        out["approval_status"] = (
            capo_codecommit.types.approval_state._deserialize_aws_json_1_1(
                data["approvalStatus"]
            )
        )
    return out
