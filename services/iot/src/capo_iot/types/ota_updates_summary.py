"""Generated from Smithy shape ``com.amazonaws.iot#OTAUpdatesSummary``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.ota_update_summary

OTAUpdatesSummary: TypeAlias = list[
    "capo_iot.types.ota_update_summary.OTAUpdateSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> OTAUpdatesSummary:
    import capo_iot.types.ota_update_summary

    out: OTAUpdatesSummary = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.ota_update_summary._deserialize_json(item))
    return out
