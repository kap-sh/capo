"""Generated from Smithy shape ``com.amazonaws.iotwireless#MulticastWirelessMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.lo_ra_wan_multicast_metadata


class MulticastWirelessMetadata(TypedDict, closed=True):
    lo_ra_wan: NotRequired[
        "capo_iot_wireless.types.lo_ra_wan_multicast_metadata.LoRaWANMulticastMetadata"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: MulticastWirelessMetadata) -> dict:
    out: dict = {}
    if "lo_ra_wan" in value:
        import capo_iot_wireless.types.lo_ra_wan_multicast_metadata

        out["LoRaWAN"] = (
            capo_iot_wireless.types.lo_ra_wan_multicast_metadata._serialize_json(
                value["lo_ra_wan"]
            )
        )
    return out
