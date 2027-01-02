"""Generated from Smithy shape ``com.amazonaws.iotwireless#StartMulticastGroupSessionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.lo_ra_wan_multicast_session
    import capo_iot_wireless.types.multicast_group_id


class StartMulticastGroupSessionRequest(TypedDict, closed=True):
    id: "capo_iot_wireless.types.multicast_group_id.MulticastGroupId"
    lo_ra_wan: (
        "capo_iot_wireless.types.lo_ra_wan_multicast_session.LoRaWANMulticastSession"
    )


# --- restJson1 ser/de ---
def _serialize_json(value: StartMulticastGroupSessionRequest) -> dict:
    out: dict = {}
    import capo_iot_wireless.types.lo_ra_wan_multicast_session

    out["LoRaWAN"] = (
        capo_iot_wireless.types.lo_ra_wan_multicast_session._serialize_json(
            value["lo_ra_wan"]
        )
    )
    return out
