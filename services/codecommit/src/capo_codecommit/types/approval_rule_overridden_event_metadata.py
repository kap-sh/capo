"""Generated from Smithy shape ``com.amazonaws.codecommit#ApprovalRuleOverriddenEventMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.override_status
    import capo_codecommit.types.revision_id


class ApprovalRuleOverriddenEventMetadata(TypedDict, closed=True):
    revision_id: NotRequired["capo_codecommit.types.revision_id.RevisionId"]
    """<p>The revision ID of the pull request when the override event occurred.</p>"""
    override_status: NotRequired["capo_codecommit.types.override_status.OverrideStatus"]
    """<p>The status of the override event.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ApprovalRuleOverriddenEventMetadata:
    out: ApprovalRuleOverriddenEventMetadata = {}  # type: ignore[typeddict-item]
    if data.get("revisionId") is not None:
        out["revision_id"] = data["revisionId"]
    if data.get("overrideStatus") is not None:
        import capo_codecommit.types.override_status

        out["override_status"] = (
            capo_codecommit.types.override_status._deserialize_aws_json_1_1(
                data["overrideStatus"]
            )
        )
    return out
