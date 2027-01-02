"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#GetVehicleStatusResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotfleetwise.types.next_token
    import capo_iotfleetwise.types.vehicle_status_list


class GetVehicleStatusResponse(TypedDict, closed=True):
    campaigns: NotRequired[
        "capo_iotfleetwise.types.vehicle_status_list.VehicleStatusList"
    ]
    """<p> Lists information about the state of the vehicle with deployed campaigns. </p>"""
    next_token: NotRequired["capo_iotfleetwise.types.next_token.nextToken"]
    """<p> The token to retrieve the next set of results, or <code>null</code> if there are no more results. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> GetVehicleStatusResponse:
    out: GetVehicleStatusResponse = {}  # type: ignore[typeddict-item]
    if data.get("campaigns") is not None:
        import capo_iotfleetwise.types.vehicle_status_list

        out["campaigns"] = (
            capo_iotfleetwise.types.vehicle_status_list._deserialize_aws_json_1_0(
                data["campaigns"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
