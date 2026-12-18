"""Generated from Smithy shape ``com.amazonaws.iotwireless#ResetResourceLogLevelRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.resource_identifier
    import capo_iot_wireless.types.resource_type


class ResetResourceLogLevelRequest(TypedDict, closed=True):
    resource_identifier: (
        "capo_iot_wireless.types.resource_identifier.ResourceIdentifier"
    )
    resource_type: "capo_iot_wireless.types.resource_type.ResourceType"
    """<p>The type of resource, which can be <code>WirelessDevice</code>, <code>WirelessGateway</code>, or <code>FuotaTask</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ResetResourceLogLevelRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ResetResourceLogLevelRequest:
    out: ResetResourceLogLevelRequest = {}  # type: ignore[typeddict-item]
    if data.get("ResourceIdentifier") is not None:
        out["resource_identifier"] = data["ResourceIdentifier"]
    else:
        out["resource_identifier"] = ""
    if data.get("ResourceType") is not None:
        out["resource_type"] = data["ResourceType"]
    else:
        out["resource_type"] = ""
    return out
