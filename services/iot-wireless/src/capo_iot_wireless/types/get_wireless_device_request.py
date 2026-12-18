"""Generated from Smithy shape ``com.amazonaws.iotwireless#GetWirelessDeviceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.identifier
    import capo_iot_wireless.types.wireless_device_id_type


class GetWirelessDeviceRequest(TypedDict, closed=True):
    identifier: "capo_iot_wireless.types.identifier.Identifier"
    """<p>The identifier of the wireless device to get.</p>"""
    identifier_type: (
        "capo_iot_wireless.types.wireless_device_id_type.WirelessDeviceIdType"
    )
    """<p>The type of identifier used in <code>identifier</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetWirelessDeviceRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetWirelessDeviceRequest:
    out: GetWirelessDeviceRequest = {}  # type: ignore[typeddict-item]
    if data.get("Identifier") is not None:
        out["identifier"] = data["Identifier"]
    else:
        out["identifier"] = ""
    if data.get("IdentifierType") is not None:
        import capo_iot_wireless.types.wireless_device_id_type

        out["identifier_type"] = (
            capo_iot_wireless.types.wireless_device_id_type.deserialize_json(
                data["IdentifierType"]
            )
        )
    else:
        import typing

        out["identifier_type"] = typing.cast(
            "capo_iot_wireless.types.wireless_device_id_type.WirelessDeviceIdType", ""
        )
    return out
