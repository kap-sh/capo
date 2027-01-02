"""Generated from Smithy shape ``com.amazonaws.customerprofiles#ListEventStreamsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.event_stream_summary_list
    import capo_customer_profiles.types.token


class ListEventStreamsResponse(TypedDict, closed=True):
    items: NotRequired[
        "capo_customer_profiles.types.event_stream_summary_list.EventStreamSummaryList"
    ]
    """<p>Contains summary information about an EventStream.</p>"""
    next_token: NotRequired["capo_customer_profiles.types.token.token"]
    """<p>Identifies the next page of results to return.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListEventStreamsResponse:
    out: ListEventStreamsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Items") is not None:
        import capo_customer_profiles.types.event_stream_summary_list

        out["items"] = (
            capo_customer_profiles.types.event_stream_summary_list._deserialize_json(
                data["Items"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
