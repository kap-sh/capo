"""Generated from Smithy shape ``com.amazonaws.iotwireless#LoRaWANGatewayCurrentVersion``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.lo_ra_wan_gateway_version


class LoRaWANGatewayCurrentVersion(TypedDict, closed=True):
    current_version: NotRequired[
        "capo_iot_wireless.types.lo_ra_wan_gateway_version.LoRaWANGatewayVersion"
    ]
    """<p>The version of the gateways that should receive the update.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LoRaWANGatewayCurrentVersion:
    out: LoRaWANGatewayCurrentVersion = {}  # type: ignore[typeddict-item]
    if data.get("CurrentVersion") is not None:
        import capo_iot_wireless.types.lo_ra_wan_gateway_version

        out["current_version"] = (
            capo_iot_wireless.types.lo_ra_wan_gateway_version._deserialize_json(
                data["CurrentVersion"]
            )
        )
    return out
