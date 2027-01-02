"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#ListVehiclesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotfleetwise.types.next_token
    import capo_iotfleetwise.types.vehicle_summaries


class ListVehiclesResponse(TypedDict, closed=True):
    vehicle_summaries: NotRequired[
        "capo_iotfleetwise.types.vehicle_summaries.vehicleSummaries"
    ]
    """<p> A list of vehicles and information about them. </p>"""
    next_token: NotRequired["capo_iotfleetwise.types.next_token.nextToken"]
    """<p> The token to retrieve the next set of results, or <code>null</code> if there are no more results. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListVehiclesResponse:
    out: ListVehiclesResponse = {}  # type: ignore[typeddict-item]
    if data.get("vehicleSummaries") is not None:
        import capo_iotfleetwise.types.vehicle_summaries

        out["vehicle_summaries"] = (
            capo_iotfleetwise.types.vehicle_summaries._deserialize_aws_json_1_0(
                data["vehicleSummaries"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
