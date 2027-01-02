"""Generated from Smithy shape ``com.amazonaws.networksecuritymanager#RemediationIssueDetails``."""

from typing_extensions import NotRequired, TypedDict


class RemediationIssueDetails(TypedDict, closed=True):
    issue_type: NotRequired["str"]
    """<p>The type of remediation issue.</p>"""
    message: NotRequired["str"]
    """<p>A human-readable description of the remediation issue.</p>"""
    corrective_action: NotRequired["str"]
    """<p>A recommended action for resolving the remediation issue.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RemediationIssueDetails:
    out: RemediationIssueDetails = {}  # type: ignore[typeddict-item]
    if data.get("issueType") is not None:
        out["issue_type"] = data["issueType"]
    if data.get("message") is not None:
        out["message"] = data["message"]
    if data.get("correctiveAction") is not None:
        out["corrective_action"] = data["correctiveAction"]
    return out
