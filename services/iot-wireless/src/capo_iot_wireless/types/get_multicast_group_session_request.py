"""Generated from Smithy shape ``com.amazonaws.iotwireless#GetMulticastGroupSessionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.multicast_group_id


class GetMulticastGroupSessionRequest(TypedDict, closed=True):
    id: "capo_iot_wireless.types.multicast_group_id.MulticastGroupId"


# --- restJson1 ser/de ---
def _serialize_json(value: GetMulticastGroupSessionRequest) -> dict:
    out: dict = {}
    return out
