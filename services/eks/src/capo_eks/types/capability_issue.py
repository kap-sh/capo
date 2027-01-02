"""Generated from Smithy shape ``com.amazonaws.eks#CapabilityIssue``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.capability_issue_code
    import capo_eks.types.string


class CapabilityIssue(TypedDict, closed=True):
    code: NotRequired["capo_eks.types.capability_issue_code.CapabilityIssueCode"]
    """<p>A code identifying the type of issue. This can be used to programmatically handle specific issue types.</p>"""
    message: NotRequired["capo_eks.types.string.String"]
    """<p>A human-readable message describing the issue and potential remediation steps.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CapabilityIssue:
    out: CapabilityIssue = {}  # type: ignore[typeddict-item]
    if data.get("code") is not None:
        import capo_eks.types.capability_issue_code

        out["code"] = capo_eks.types.capability_issue_code._deserialize_json(
            data["code"]
        )
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out
