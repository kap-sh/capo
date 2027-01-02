"""Generated from Smithy shape ``com.amazonaws.inspector2#ContinuousIntegrationScanSupportedEvents``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.continuous_integration_scan_event

ContinuousIntegrationScanSupportedEvents: TypeAlias = list[
    "capo_inspector2.types.continuous_integration_scan_event.ContinuousIntegrationScanEvent"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ContinuousIntegrationScanSupportedEvents) -> list:
    import capo_inspector2.types.continuous_integration_scan_event

    out: list = []
    for item in value:
        out.append(
            capo_inspector2.types.continuous_integration_scan_event._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> ContinuousIntegrationScanSupportedEvents:
    import capo_inspector2.types.continuous_integration_scan_event

    out: ContinuousIntegrationScanSupportedEvents = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_inspector2.types.continuous_integration_scan_event._deserialize_json(
                item
            )
        )
    return out
