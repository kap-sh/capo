"""Generated from Smithy shape ``com.amazonaws.iotevents#ListInputRoutingsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_events.types.input_identifier
    import capo_iot_events.types.max_results
    import capo_iot_events.types.next_token


class ListInputRoutingsRequest(TypedDict, closed=True):
    input_identifier: "capo_iot_events.types.input_identifier.InputIdentifier"
    """<p> The identifer of the routed input. </p>"""
    max_results: NotRequired["capo_iot_events.types.max_results.MaxResults"]
    """<p> The maximum number of results to be returned per request. </p>"""
    next_token: NotRequired["capo_iot_events.types.next_token.NextToken"]
    """<p> The token that you can use to return the next set of results. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListInputRoutingsRequest) -> dict:
    out: dict = {}
    import capo_iot_events.types.input_identifier

    out["inputIdentifier"] = capo_iot_events.types.input_identifier._serialize_json(
        value["input_identifier"]
    )
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out
