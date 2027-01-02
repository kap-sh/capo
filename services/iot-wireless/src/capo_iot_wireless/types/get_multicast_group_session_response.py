"""Generated from Smithy shape ``com.amazonaws.iotwireless#GetMulticastGroupSessionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.lo_ra_wan_multicast_session


class GetMulticastGroupSessionResponse(TypedDict, closed=True):
    lo_ra_wan: NotRequired[
        "capo_iot_wireless.types.lo_ra_wan_multicast_session.LoRaWANMulticastSession"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetMulticastGroupSessionResponse:
    out: GetMulticastGroupSessionResponse = {}  # type: ignore[typeddict-item]
    if data.get("LoRaWAN") is not None:
        import capo_iot_wireless.types.lo_ra_wan_multicast_session

        out["lo_ra_wan"] = (
            capo_iot_wireless.types.lo_ra_wan_multicast_session._deserialize_json(
                data["LoRaWAN"]
            )
        )
    return out
