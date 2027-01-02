"""Generated from Smithy shape ``com.amazonaws.qbusiness#GetGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.group_status_detail
    import capo_qbusiness.types.group_status_details


class GetGroupResponse(TypedDict, closed=True):
    status: NotRequired["capo_qbusiness.types.group_status_detail.GroupStatusDetail"]
    """<p>The current status of the group.</p>"""
    status_history: NotRequired[
        "capo_qbusiness.types.group_status_details.GroupStatusDetails"
    ]
    """<p>The status history of the group.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetGroupResponse:
    out: GetGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_qbusiness.types.group_status_detail

        out["status"] = capo_qbusiness.types.group_status_detail._deserialize_json(
            data["status"]
        )
    if data.get("statusHistory") is not None:
        import capo_qbusiness.types.group_status_details

        out["status_history"] = (
            capo_qbusiness.types.group_status_details._deserialize_json(
                data["statusHistory"]
            )
        )
    return out
