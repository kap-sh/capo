"""Generated from Smithy shape ``com.amazonaws.iotwireless#GnssCaptures``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_wireless.types.gnss_capture

GnssCaptures: TypeAlias = list["capo_iot_wireless.types.gnss_capture.GnssCapture"]


# --- restJson1 ser/de ---
def _serialize_json(value: GnssCaptures) -> list:
    import capo_iot_wireless.types.gnss_capture

    out: list = []
    for item in value:
        out.append(capo_iot_wireless.types.gnss_capture._serialize_json(item))
    return out
