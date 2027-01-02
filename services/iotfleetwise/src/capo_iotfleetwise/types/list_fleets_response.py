"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#ListFleetsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotfleetwise.types.fleet_summaries
    import capo_iotfleetwise.types.next_token


class ListFleetsResponse(TypedDict, closed=True):
    fleet_summaries: NotRequired[
        "capo_iotfleetwise.types.fleet_summaries.fleetSummaries"
    ]
    """<p> A list of information for each fleet. </p>"""
    next_token: NotRequired["capo_iotfleetwise.types.next_token.nextToken"]
    """<p> The token to retrieve the next set of results, or <code>null</code> if there are no more results. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListFleetsResponse:
    out: ListFleetsResponse = {}  # type: ignore[typeddict-item]
    if data.get("fleetSummaries") is not None:
        import capo_iotfleetwise.types.fleet_summaries

        out["fleet_summaries"] = (
            capo_iotfleetwise.types.fleet_summaries._deserialize_aws_json_1_0(
                data["fleetSummaries"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
