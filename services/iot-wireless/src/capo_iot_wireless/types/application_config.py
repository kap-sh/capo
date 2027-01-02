"""Generated from Smithy shape ``com.amazonaws.iotwireless#ApplicationConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.application_config_type
    import capo_iot_wireless.types.destination_name
    import capo_iot_wireless.types.f_port


class ApplicationConfig(TypedDict, closed=True):
    f_port: NotRequired["capo_iot_wireless.types.f_port.FPort"]
    type: NotRequired[
        "capo_iot_wireless.types.application_config_type.ApplicationConfigType"
    ]
    """<p>Application type, which can be specified to obtain real-time position information of your LoRaWAN device.</p>"""
    destination_name: NotRequired[
        "capo_iot_wireless.types.destination_name.DestinationName"
    ]
    """<p>The name of the position data destination that describes the AWS IoT rule that processes the device's position data for use by AWS IoT Core for LoRaWAN.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ApplicationConfig) -> dict:
    out: dict = {}
    if "f_port" in value:
        out["FPort"] = value["f_port"]
    if "type" in value:
        import capo_iot_wireless.types.application_config_type

        out["Type"] = capo_iot_wireless.types.application_config_type._serialize_json(
            value["type"]
        )
    if "destination_name" in value:
        out["DestinationName"] = value["destination_name"]
    return out


def _deserialize_json(data: dict) -> ApplicationConfig:
    out: ApplicationConfig = {}  # type: ignore[typeddict-item]
    if data.get("FPort") is not None:
        out["f_port"] = data["FPort"]
    if data.get("Type") is not None:
        import capo_iot_wireless.types.application_config_type

        out["type"] = capo_iot_wireless.types.application_config_type._deserialize_json(
            data["Type"]
        )
    if data.get("DestinationName") is not None:
        out["destination_name"] = data["DestinationName"]
    return out
