"""Generated from Smithy shape ``com.amazonaws.connect#ListHoursOfOperationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.hours_of_operation_summary_list
    import capo_connect.types.next_token


class ListHoursOfOperationsResponse(TypedDict, closed=True):
    hours_of_operation_summary_list: NotRequired[
        "capo_connect.types.hours_of_operation_summary_list.HoursOfOperationSummaryList"
    ]
    """<p>Information about the hours of operation.</p>"""
    next_token: NotRequired["capo_connect.types.next_token.NextToken"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListHoursOfOperationsResponse:
    out: ListHoursOfOperationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("HoursOfOperationSummaryList") is not None:
        import capo_connect.types.hours_of_operation_summary_list

        out["hours_of_operation_summary_list"] = (
            capo_connect.types.hours_of_operation_summary_list._deserialize_json(
                data["HoursOfOperationSummaryList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
