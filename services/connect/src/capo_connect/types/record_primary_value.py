"""Generated from Smithy shape ``com.amazonaws.connect#RecordPrimaryValue``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.data_table_id
    import capo_connect.types.primary_values_response_set
    import capo_connect.types.region_name
    import capo_connect.types.timestamp


class RecordPrimaryValue(TypedDict, closed=True):
    record_id: NotRequired["capo_connect.types.data_table_id.DataTableId"]
    """<p>The value's record ID.</p>"""
    primary_values: NotRequired[
        "capo_connect.types.primary_values_response_set.PrimaryValuesResponseSet"
    ]
    """<p>The value's primary values.</p>"""
    last_modified_time: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The value's last modified time.</p>"""
    last_modified_region: NotRequired["capo_connect.types.region_name.RegionName"]
    """<p>The value's last modified region.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RecordPrimaryValue:
    out: RecordPrimaryValue = {}  # type: ignore[typeddict-item]
    if data.get("RecordId") is not None:
        out["record_id"] = data["RecordId"]
    if data.get("PrimaryValues") is not None:
        import capo_connect.types.primary_values_response_set

        out["primary_values"] = (
            capo_connect.types.primary_values_response_set._deserialize_json(
                data["PrimaryValues"]
            )
        )
    if data.get("LastModifiedTime") is not None:
        import capo_connect.types.timestamp

        out["last_modified_time"] = capo_connect.types.timestamp._deserialize_json(
            data["LastModifiedTime"]
        )
    if data.get("LastModifiedRegion") is not None:
        out["last_modified_region"] = data["LastModifiedRegion"]
    return out
