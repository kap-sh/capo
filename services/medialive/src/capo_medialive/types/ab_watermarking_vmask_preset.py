"""Generated from Smithy shape ``com.amazonaws.medialive#AbWatermarkingVmaskPreset``."""

from typing import Literal, TypeAlias, cast

"""Preset for the visibility mask mode."""
AbWatermarkingVmaskPreset: TypeAlias = Literal[
    "CUSTOM",
    "LIGHT",
    "MEDIUM",
    "STRONG",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AbWatermarkingVmaskPreset) -> str:
    return value


def _deserialize_json(data: str) -> AbWatermarkingVmaskPreset:
    return cast(AbWatermarkingVmaskPreset, data)
