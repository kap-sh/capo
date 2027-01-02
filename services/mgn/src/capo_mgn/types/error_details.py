"""Generated from Smithy shape ``com.amazonaws.mgn#ErrorDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.bounded_string
    import capo_mgn.types.large_bounded_string


class ErrorDetails(TypedDict, closed=True):
    message: NotRequired["capo_mgn.types.large_bounded_string.LargeBoundedString"]
    """<p>Error details message.</p>"""
    code: NotRequired["capo_mgn.types.bounded_string.BoundedString"]
    """<p>Error details code.</p>"""
    resource_id: NotRequired["capo_mgn.types.large_bounded_string.LargeBoundedString"]
    """<p>Error details resourceId.</p>"""
    resource_type: NotRequired["capo_mgn.types.large_bounded_string.LargeBoundedString"]
    """<p>Error details resourceType.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ErrorDetails:
    out: ErrorDetails = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    if data.get("code") is not None:
        out["code"] = data["code"]
    if data.get("resourceId") is not None:
        out["resource_id"] = data["resourceId"]
    if data.get("resourceType") is not None:
        out["resource_type"] = data["resourceType"]
    return out
