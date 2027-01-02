"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#ListFleetsForVehicleResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotfleetwise.types.fleets
    import capo_iotfleetwise.types.next_token


class ListFleetsForVehicleResponse(TypedDict, closed=True):
    fleets: NotRequired["capo_iotfleetwise.types.fleets.fleets"]
    """<p> A list of fleet IDs that the vehicle is associated with. </p>"""
    next_token: NotRequired["capo_iotfleetwise.types.next_token.nextToken"]
    """<p> The token to retrieve the next set of results, or <code>null</code> if there are no more results. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListFleetsForVehicleResponse:
    out: ListFleetsForVehicleResponse = {}  # type: ignore[typeddict-item]
    if data.get("fleets") is not None:
        import capo_iotfleetwise.types.fleets

        out["fleets"] = capo_iotfleetwise.types.fleets._deserialize_aws_json_1_0(
            data["fleets"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
