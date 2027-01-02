"""Generated from Smithy shape ``com.amazonaws.connect#HoursOfOperationSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.arn
    import capo_connect.types.hours_of_operation_id
    import capo_connect.types.hours_of_operation_name
    import capo_connect.types.region_name
    import capo_connect.types.timestamp


class HoursOfOperationSummary(TypedDict, closed=True):
    id: NotRequired["capo_connect.types.hours_of_operation_id.HoursOfOperationId"]
    """<p>The identifier of the hours of operation.</p>"""
    arn: NotRequired["capo_connect.types.arn.ARN"]
    """<p>The Amazon Resource Name (ARN) of the hours of operation.</p>"""
    name: NotRequired["capo_connect.types.hours_of_operation_name.HoursOfOperationName"]
    """<p>The name of the hours of operation.</p>"""
    last_modified_time: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The timestamp when this resource was last modified.</p>"""
    last_modified_region: NotRequired["capo_connect.types.region_name.RegionName"]
    """<p>The Amazon Web Services Region where this resource was last modified.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> HoursOfOperationSummary:
    out: HoursOfOperationSummary = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("LastModifiedTime") is not None:
        import capo_connect.types.timestamp

        out["last_modified_time"] = capo_connect.types.timestamp._deserialize_json(
            data["LastModifiedTime"]
        )
    if data.get("LastModifiedRegion") is not None:
        out["last_modified_region"] = data["LastModifiedRegion"]
    return out
