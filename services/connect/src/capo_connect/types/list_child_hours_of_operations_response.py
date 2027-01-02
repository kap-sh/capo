"""Generated from Smithy shape ``com.amazonaws.connect#ListChildHoursOfOperationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.child_hours_of_operations_list
    import capo_connect.types.next_token
    import capo_connect.types.region_name
    import capo_connect.types.timestamp


class ListChildHoursOfOperationsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_connect.types.next_token.NextToken"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""
    child_hours_of_operations_summary_list: NotRequired[
        "capo_connect.types.child_hours_of_operations_list.ChildHoursOfOperationsList"
    ]
    """<p>Information about the hours of operation.</p>"""
    last_modified_time: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The timestamp when this resource was last modified.</p>"""
    last_modified_region: NotRequired["capo_connect.types.region_name.RegionName"]
    """<p>The Amazon Web Services Region where this resource was last modified.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListChildHoursOfOperationsResponse:
    out: ListChildHoursOfOperationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("ChildHoursOfOperationsSummaryList") is not None:
        import capo_connect.types.child_hours_of_operations_list

        out["child_hours_of_operations_summary_list"] = (
            capo_connect.types.child_hours_of_operations_list._deserialize_json(
                data["ChildHoursOfOperationsSummaryList"]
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
