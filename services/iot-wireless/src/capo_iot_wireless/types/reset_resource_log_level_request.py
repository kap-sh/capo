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
def _serialize_json(value: ResetResourceLogLevelRequest) -> dict:
    out: dict = {}
    return out
