"""Generated from Smithy shape ``com.amazonaws.iotwireless#ListDestinationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.destination_list
    import capo_iot_wireless.types.next_token


class ListDestinationsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_iot_wireless.types.next_token.NextToken"]
    """<p>The token to use to get the next set of results, or <b>null</b> if there are no additional results.</p>"""
    destination_list: NotRequired[
        "capo_iot_wireless.types.destination_list.DestinationList"
    ]
    """<p>The list of destinations.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDestinationsResponse:
    out: ListDestinationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("DestinationList") is not None:
        import capo_iot_wireless.types.destination_list

        out["destination_list"] = (
            capo_iot_wireless.types.destination_list._deserialize_json(
                data["DestinationList"]
            )
        )
    return out
