"""Generated from Smithy shape ``com.amazonaws.iotwireless#GetPositionConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.destination_name
    import capo_iot_wireless.types.position_solver_details


class GetPositionConfigurationResponse(TypedDict, closed=True):
    solvers: NotRequired[
        "capo_iot_wireless.types.position_solver_details.PositionSolverDetails"
    ]
    """<p>The wrapper for the solver configuration details object.</p>"""
    destination: NotRequired["capo_iot_wireless.types.destination_name.DestinationName"]
    """<p>The position data destination that describes the AWS IoT rule that processes the device's position data for use by AWS IoT Core for LoRaWAN.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetPositionConfigurationResponse:
    out: GetPositionConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("Solvers") is not None:
        import capo_iot_wireless.types.position_solver_details

        out["solvers"] = (
            capo_iot_wireless.types.position_solver_details._deserialize_json(
                data["Solvers"]
            )
        )
    if data.get("Destination") is not None:
        out["destination"] = data["Destination"]
    return out
