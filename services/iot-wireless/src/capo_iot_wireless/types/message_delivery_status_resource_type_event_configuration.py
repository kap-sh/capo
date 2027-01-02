"""Generated from Smithy shape ``com.amazonaws.iotwireless#MessageDeliveryStatusResourceTypeEventConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.sidewalk_resource_type_event_configuration


class MessageDeliveryStatusResourceTypeEventConfiguration(TypedDict, closed=True):
    sidewalk: NotRequired[
        "capo_iot_wireless.types.sidewalk_resource_type_event_configuration.SidewalkResourceTypeEventConfiguration"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: MessageDeliveryStatusResourceTypeEventConfiguration) -> dict:
    out: dict = {}
    if "sidewalk" in value:
        import capo_iot_wireless.types.sidewalk_resource_type_event_configuration

        out["Sidewalk"] = (
            capo_iot_wireless.types.sidewalk_resource_type_event_configuration._serialize_json(
                value["sidewalk"]
            )
        )
    return out


def _deserialize_json(
    data: dict,
) -> MessageDeliveryStatusResourceTypeEventConfiguration:
    out: MessageDeliveryStatusResourceTypeEventConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("Sidewalk") is not None:
        import capo_iot_wireless.types.sidewalk_resource_type_event_configuration

        out["sidewalk"] = (
            capo_iot_wireless.types.sidewalk_resource_type_event_configuration._deserialize_json(
                data["Sidewalk"]
            )
        )
    return out
