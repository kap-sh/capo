"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#ListVehiclesInFleetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotfleetwise.types.next_token
    import capo_iotfleetwise.types.vehicles


class ListVehiclesInFleetResponse(TypedDict, closed=True):
    vehicles: NotRequired["capo_iotfleetwise.types.vehicles.vehicles"]
    """<p> A list of vehicles associated with the fleet. </p>"""
    next_token: NotRequired["capo_iotfleetwise.types.next_token.nextToken"]
    """<p> The token to retrieve the next set of results, or <code>null</code> if there are no more results. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListVehiclesInFleetResponse:
    out: ListVehiclesInFleetResponse = {}  # type: ignore[typeddict-item]
    if data.get("vehicles") is not None:
        import capo_iotfleetwise.types.vehicles

        out["vehicles"] = capo_iotfleetwise.types.vehicles._deserialize_aws_json_1_0(
            data["vehicles"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
