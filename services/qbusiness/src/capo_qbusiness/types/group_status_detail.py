"""Generated from Smithy shape ``com.amazonaws.qbusiness#GroupStatusDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.error_detail
    import capo_qbusiness.types.group_status
    import capo_qbusiness.types.timestamp


class GroupStatusDetail(TypedDict, closed=True):
    status: NotRequired["capo_qbusiness.types.group_status.GroupStatus"]
    """<p>The status of a group.</p>"""
    last_updated_at: NotRequired["capo_qbusiness.types.timestamp.Timestamp"]
    """<p>The Unix timestamp when the Amazon Q Business application was last updated.</p>"""
    error_detail: NotRequired["capo_qbusiness.types.error_detail.ErrorDetail"]
    """<p>The details of an error associated a group status.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GroupStatusDetail:
    out: GroupStatusDetail = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_qbusiness.types.group_status

        out["status"] = capo_qbusiness.types.group_status._deserialize_json(
            data["status"]
        )
    if data.get("lastUpdatedAt") is not None:
        import capo_qbusiness.types.timestamp

        out["last_updated_at"] = capo_qbusiness.types.timestamp._deserialize_json(
            data["lastUpdatedAt"]
        )
    if data.get("errorDetail") is not None:
        import capo_qbusiness.types.error_detail

        out["error_detail"] = capo_qbusiness.types.error_detail._deserialize_json(
            data["errorDetail"]
        )
    return out
