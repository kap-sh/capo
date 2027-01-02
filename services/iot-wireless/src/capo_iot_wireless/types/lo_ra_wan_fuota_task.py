"""Generated from Smithy shape ``com.amazonaws.iotwireless#LoRaWANFuotaTask``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.supported_rf_region


class LoRaWANFuotaTask(TypedDict, closed=True):
    rf_region: NotRequired[
        "capo_iot_wireless.types.supported_rf_region.SupportedRfRegion"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: LoRaWANFuotaTask) -> dict:
    out: dict = {}
    if "rf_region" in value:
        import capo_iot_wireless.types.supported_rf_region

        out["RfRegion"] = capo_iot_wireless.types.supported_rf_region._serialize_json(
            value["rf_region"]
        )
    return out
