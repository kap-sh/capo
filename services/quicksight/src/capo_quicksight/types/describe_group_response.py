"""Generated from Smithy shape ``com.amazonaws.quicksight#DescribeGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.group
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string


class DescribeGroupResponse(TypedDict, closed=True):
    group: NotRequired["capo_quicksight.types.group.Group"]
    """<p>The name of the group.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeGroupResponse:
    out: DescribeGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("Group") is not None:
        import capo_quicksight.types.group

        out["group"] = capo_quicksight.types.group._deserialize_json(data["Group"])
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
