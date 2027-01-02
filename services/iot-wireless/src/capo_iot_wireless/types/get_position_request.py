"""Generated from Smithy shape ``com.amazonaws.iotwireless#GetPositionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.position_resource_identifier
    import capo_iot_wireless.types.position_resource_type


class GetPositionRequest(TypedDict, closed=True):
    resource_identifier: "capo_iot_wireless.types.position_resource_identifier.PositionResourceIdentifier"
    """<p>Resource identifier used to retrieve the position information.</p>"""
    resource_type: "capo_iot_wireless.types.position_resource_type.PositionResourceType"
    """<p>Resource type of the resource for which position information is retrieved.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetPositionRequest) -> dict:
    out: dict = {}
    return out
