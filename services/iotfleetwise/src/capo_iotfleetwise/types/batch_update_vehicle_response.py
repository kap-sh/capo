"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#BatchUpdateVehicleResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotfleetwise.types.update_vehicle_errors
    import capo_iotfleetwise.types.update_vehicle_response_items


class BatchUpdateVehicleResponse(TypedDict, closed=True):
    vehicles: NotRequired[
        "capo_iotfleetwise.types.update_vehicle_response_items.updateVehicleResponseItems"
    ]
    """<p> A list of information about the batch of updated vehicles. </p> <note> <p>This list contains only unique IDs for the vehicles that were updated.</p> </note>"""
    errors: NotRequired[
        "capo_iotfleetwise.types.update_vehicle_errors.updateVehicleErrors"
    ]
    """<p>A list of information about errors returned while updating a batch of vehicles, or, if there aren't any errors, an empty list.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> BatchUpdateVehicleResponse:
    out: BatchUpdateVehicleResponse = {}  # type: ignore[typeddict-item]
    if data.get("vehicles") is not None:
        import capo_iotfleetwise.types.update_vehicle_response_items

        out["vehicles"] = (
            capo_iotfleetwise.types.update_vehicle_response_items._deserialize_aws_json_1_0(
                data["vehicles"]
            )
        )
    if data.get("errors") is not None:
        import capo_iotfleetwise.types.update_vehicle_errors

        out["errors"] = (
            capo_iotfleetwise.types.update_vehicle_errors._deserialize_aws_json_1_0(
                data["errors"]
            )
        )
    return out
