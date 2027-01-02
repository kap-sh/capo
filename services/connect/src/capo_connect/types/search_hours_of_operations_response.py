"""Generated from Smithy shape ``com.amazonaws.connect#SearchHoursOfOperationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.approximate_total_count
    import capo_connect.types.hours_of_operation_list
    import capo_connect.types.next_token2500


class SearchHoursOfOperationsResponse(TypedDict, closed=True):
    hours_of_operations: NotRequired[
        "capo_connect.types.hours_of_operation_list.HoursOfOperationList"
    ]
    """<p>Information about the hours of operations.</p>"""
    next_token: NotRequired["capo_connect.types.next_token2500.NextToken2500"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""
    approximate_total_count: NotRequired[
        "capo_connect.types.approximate_total_count.ApproximateTotalCount"
    ]
    """<p>The total number of hours of operations which matched your search query.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SearchHoursOfOperationsResponse:
    out: SearchHoursOfOperationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("HoursOfOperations") is not None:
        import capo_connect.types.hours_of_operation_list

        out["hours_of_operations"] = (
            capo_connect.types.hours_of_operation_list._deserialize_json(
                data["HoursOfOperations"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("ApproximateTotalCount") is not None:
        out["approximate_total_count"] = data["ApproximateTotalCount"]
    return out
