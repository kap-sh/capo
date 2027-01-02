"""Generated from Smithy shape ``com.amazonaws.qbusiness#DataSource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.data_source_id
    import capo_qbusiness.types.data_source_name
    import capo_qbusiness.types.data_source_status
    import capo_qbusiness.types.string
    import capo_qbusiness.types.timestamp


class DataSource(TypedDict, closed=True):
    display_name: NotRequired["capo_qbusiness.types.data_source_name.DataSourceName"]
    """<p>The name of the Amazon Q Business data source.</p>"""
    data_source_id: NotRequired["capo_qbusiness.types.data_source_id.DataSourceId"]
    """<p>The identifier of the Amazon Q Business data source.</p>"""
    type: NotRequired["capo_qbusiness.types.string.String"]
    """<p>The type of the Amazon Q Business data source.</p>"""
    created_at: NotRequired["capo_qbusiness.types.timestamp.Timestamp"]
    """<p>The Unix timestamp when the Amazon Q Business data source was created.</p>"""
    updated_at: NotRequired["capo_qbusiness.types.timestamp.Timestamp"]
    """<p>The Unix timestamp when the Amazon Q Business data source was last updated. </p>"""
    status: NotRequired["capo_qbusiness.types.data_source_status.DataSourceStatus"]
    """<p>The status of the Amazon Q Business data source.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DataSource:
    out: DataSource = {}  # type: ignore[typeddict-item]
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    if data.get("dataSourceId") is not None:
        out["data_source_id"] = data["dataSourceId"]
    if data.get("type") is not None:
        out["type"] = data["type"]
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
        import capo_qbusiness.types.data_source_status

        out["status"] = capo_qbusiness.types.data_source_status._deserialize_json(
            data["status"]
        )
    return out
