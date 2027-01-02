"""Generated from Smithy shape ``com.amazonaws.quicksight#DescribeUserResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string
    import capo_quicksight.types.user


class DescribeUserResponse(TypedDict, closed=True):
    user: NotRequired["capo_quicksight.types.user.User"]
    """<p>The user name.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeUserResponse:
    out: DescribeUserResponse = {}  # type: ignore[typeddict-item]
    if data.get("User") is not None:
        import capo_quicksight.types.user

        out["user"] = capo_quicksight.types.user._deserialize_json(data["User"])
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
