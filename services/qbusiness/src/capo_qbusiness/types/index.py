"""Generated from Smithy shape ``com.amazonaws.qbusiness#Index``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.index_id
    import capo_qbusiness.types.index_name
    import capo_qbusiness.types.index_status
    import capo_qbusiness.types.timestamp


class Index(TypedDict, closed=True):
    display_name: NotRequired["capo_qbusiness.types.index_name.IndexName"]
    """<p>The name of the index.</p>"""
    index_id: NotRequired["capo_qbusiness.types.index_id.IndexId"]
    """<p>The identifier for the index.</p>"""
    created_at: NotRequired["capo_qbusiness.types.timestamp.Timestamp"]
    """<p>The Unix timestamp when the index was created.</p>"""
    updated_at: NotRequired["capo_qbusiness.types.timestamp.Timestamp"]
    """<p>The Unix timestamp when the index was last updated.</p>"""
    status: NotRequired["capo_qbusiness.types.index_status.IndexStatus"]
    """<p>The current status of the index. When the status is <code>ACTIVE</code>, the index is ready.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Index:
    out: Index = {}  # type: ignore[typeddict-item]
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    if data.get("indexId") is not None:
        out["index_id"] = data["indexId"]
    if data.get("createdAt") is not None:
        import capo_qbusiness.types.timestamp

        out["created_at"] = capo_qbusiness.types.timestamp._deserialize_json(
            data["createdAt"]
        )
    if data.get("updatedAt") is not None:
        import capo_qbusiness.types.timestamp

        out["updated_at"] = capo_qbusiness.types.timestamp._deserialize_json(
            data["updatedAt"]
        )
    if data.get("status") is not None:
        import capo_qbusiness.types.index_status

        out["status"] = capo_qbusiness.types.index_status._deserialize_json(
            data["status"]
        )
    return out
