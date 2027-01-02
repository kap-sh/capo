"""Generated from Smithy shape ``com.amazonaws.iotwireless#BeaconingFrequencies``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_wireless.types.beaconing_frequency

BeaconingFrequencies: TypeAlias = list[
    "capo_iot_wireless.types.beaconing_frequency.BeaconingFrequency"
]


# --- restJson1 ser/de ---
def _serialize_json(value: BeaconingFrequencies) -> list:
    return list(value)


def _deserialize_json(data: list) -> BeaconingFrequencies:
    return [item for item in data if item is not None]
