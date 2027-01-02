"""Generated from Smithy shape ``com.amazonaws.iotwireless#LoRaWANFuotaTaskGetInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.rf_region
    import capo_iot_wireless.types.start_time


class LoRaWANFuotaTaskGetInfo(TypedDict, closed=True):
    rf_region: NotRequired["capo_iot_wireless.types.rf_region.RfRegion"]
    start_time: NotRequired["capo_iot_wireless.types.start_time.StartTime"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LoRaWANFuotaTaskGetInfo:
    out: LoRaWANFuotaTaskGetInfo = {}  # type: ignore[typeddict-item]
    if data.get("RfRegion") is not None:
        out["rf_region"] = data["RfRegion"]
    if data.get("StartTime") is not None:
        import capo_iot_wireless.types.start_time

        out["start_time"] = capo_iot_wireless.types.start_time._deserialize_json(
            data["StartTime"]
        )
    return out
