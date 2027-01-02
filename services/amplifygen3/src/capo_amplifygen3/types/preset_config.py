"""Generated from Smithy shape ``com.amazonaws.amplifygen3#PresetConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.rollout_preset


class PresetConfig(TypedDict, closed=True):
    preset: "capo_amplifygen3.types.rollout_preset.RolloutPreset"
    """<p>The predefined gradual rollout schedule to use.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PresetConfig) -> dict:
    out: dict = {}
    import capo_amplifygen3.types.rollout_preset

    out["Preset"] = capo_amplifygen3.types.rollout_preset._serialize_json(
        value["preset"]
    )
    return out


def _deserialize_json(data: dict) -> PresetConfig:
    out: PresetConfig = {}  # type: ignore[typeddict-item]
    if data.get("Preset") is not None:
        import capo_amplifygen3.types.rollout_preset

        out["preset"] = capo_amplifygen3.types.rollout_preset._deserialize_json(
            data["Preset"]
        )
    else:
        import typing

        out["preset"] = typing.cast(
            "capo_amplifygen3.types.rollout_preset.RolloutPreset", ""
        )
    return out
