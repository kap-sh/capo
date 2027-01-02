"""Generated from Smithy shape ``com.amazonaws.iotevents#ListInputsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_events.types.input_summaries
    import capo_iot_events.types.next_token


class ListInputsResponse(TypedDict, closed=True):
    input_summaries: NotRequired["capo_iot_events.types.input_summaries.InputSummaries"]
    """<p>Summary information about the inputs.</p>"""
    next_token: NotRequired["capo_iot_events.types.next_token.NextToken"]
    """<p>The token that you can use to return the next set of results, or <code>null</code> if there are no more results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListInputsResponse:
    out: ListInputsResponse = {}  # type: ignore[typeddict-item]
    if data.get("inputSummaries") is not None:
        import capo_iot_events.types.input_summaries

        out["input_summaries"] = (
            capo_iot_events.types.input_summaries._deserialize_json(
                data["inputSummaries"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
