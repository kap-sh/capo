"""Generated from Smithy shape ``com.amazonaws.connect#DataTableSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.arn
    import capo_connect.types.data_table_id
    import capo_connect.types.data_table_name
    import capo_connect.types.region_name
    import capo_connect.types.timestamp


class DataTableSummary(TypedDict, closed=True):
    name: NotRequired["capo_connect.types.data_table_name.DataTableName"]
    """<p>The summary's name.</p>"""
    id: NotRequired["capo_connect.types.data_table_id.DataTableId"]
    """<p>The summary's ID.</p>"""
    arn: NotRequired["capo_connect.types.arn.ARN"]
    """<p>The summary's ARN.</p>"""
    last_modified_time: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The summary's last modified time.</p>"""
    last_modified_region: NotRequired["capo_connect.types.region_name.RegionName"]
    """<p>The summary's last modified region.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DataTableSummary:
    out: DataTableSummary = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("LastModifiedTime") is not None:
        import capo_connect.types.timestamp

        out["last_modified_time"] = capo_connect.types.timestamp._deserialize_json(
            data["LastModifiedTime"]
        )
    if data.get("LastModifiedRegion") is not None:
        out["last_modified_region"] = data["LastModifiedRegion"]
    return out
