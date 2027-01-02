"""Generated from Smithy shape ``com.amazonaws.iotwireless#PositionConfigurationItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.destination_name
    import capo_iot_wireless.types.position_resource_identifier
    import capo_iot_wireless.types.position_resource_type
    import capo_iot_wireless.types.position_solver_details


class PositionConfigurationItem(TypedDict, closed=True):
    resource_identifier: NotRequired[
        "capo_iot_wireless.types.position_resource_identifier.PositionResourceIdentifier"
    ]
    """<p>Resource identifier for the position configuration.</p>"""
    resource_type: NotRequired[
        "capo_iot_wireless.types.position_resource_type.PositionResourceType"
    ]
    """<p>Resource type of the resource for the position configuration.</p>"""
    solvers: NotRequired[
        "capo_iot_wireless.types.position_solver_details.PositionSolverDetails"
    ]
    """<p>The details of the positioning solver object used to compute the location.</p>"""
    destination: NotRequired["capo_iot_wireless.types.destination_name.DestinationName"]
    """<p>The position data destination that describes the AWS IoT rule that processes the device's position data for use by AWS IoT Core for LoRaWAN.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PositionConfigurationItem:
    out: PositionConfigurationItem = {}  # type: ignore[typeddict-item]
    if data.get("ResourceIdentifier") is not None:
        out["resource_identifier"] = data["ResourceIdentifier"]
    if data.get("ResourceType") is not None:
        import capo_iot_wireless.types.position_resource_type

        out["resource_type"] = (
            capo_iot_wireless.types.position_resource_type._deserialize_json(
                data["ResourceType"]
            )
        )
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
