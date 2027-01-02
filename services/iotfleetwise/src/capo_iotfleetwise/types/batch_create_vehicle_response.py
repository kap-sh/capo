"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#BatchCreateVehicleResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotfleetwise.types.create_vehicle_errors
    import capo_iotfleetwise.types.create_vehicle_responses


class BatchCreateVehicleResponse(TypedDict, closed=True):
    vehicles: NotRequired[
        "capo_iotfleetwise.types.create_vehicle_responses.createVehicleResponses"
    ]
    """<p> A list of information about a batch of created vehicles. For more information, see the API data type.</p>"""
    errors: NotRequired[
        "capo_iotfleetwise.types.create_vehicle_errors.createVehicleErrors"
    ]
    """<p>A list of information about creation errors, or an empty list if there aren't any errors. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> BatchCreateVehicleResponse:
    out: BatchCreateVehicleResponse = {}  # type: ignore[typeddict-item]
    if data.get("vehicles") is not None:
        import capo_iotfleetwise.types.create_vehicle_responses

        out["vehicles"] = (
            capo_iotfleetwise.types.create_vehicle_responses._deserialize_aws_json_1_0(
                data["vehicles"]
            )
        )
    if data.get("errors") is not None:
        import capo_iotfleetwise.types.create_vehicle_errors

        out["errors"] = (
            capo_iotfleetwise.types.create_vehicle_errors._deserialize_aws_json_1_0(
                data["errors"]
            )
        )
    return out
