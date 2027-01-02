"""Generated from Smithy shape ``com.amazonaws.networksecuritymanager#InvalidResourceIssue``."""

from typing_extensions import NotRequired, TypedDict


class InvalidResourceIssue(TypedDict, closed=True):
    resource_id: NotRequired["str"]
    """<p>The identifier of the resource, such as a subnet ARN.</p>"""
    expected_value: NotRequired["str"]
    """<p>The attribute value that the policy configuration requires, such as the connectivity type for a subnet.</p>"""
    actual_value: NotRequired["str"]
    """<p>The current attribute value on the resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InvalidResourceIssue:
    out: InvalidResourceIssue = {}  # type: ignore[typeddict-item]
    if data.get("resourceId") is not None:
        out["resource_id"] = data["resourceId"]
    if data.get("expectedValue") is not None:
        out["expected_value"] = data["expectedValue"]
    if data.get("actualValue") is not None:
        out["actual_value"] = data["actualValue"]
    return out
