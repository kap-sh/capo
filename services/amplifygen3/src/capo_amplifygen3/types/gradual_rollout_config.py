"""Generated from Smithy shape ``com.amazonaws.amplifygen3#GradualRolloutConfig``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_amplifygen3.errors import DeserializationError, SerializationError
from capo_amplifygen3.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_amplifygen3.types.preset_config


class GradualRolloutConfigPresetConfigMember(TypedDict, closed=True):
    PresetConfig: "capo_amplifygen3.types.preset_config.PresetConfig"


GradualRolloutConfig: TypeAlias = (
    GradualRolloutConfigPresetConfigMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: GradualRolloutConfig) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"GradualRolloutConfig: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "PresetConfig" in value:
        import capo_amplifygen3.types.preset_config

        return {
            "PresetConfig": capo_amplifygen3.types.preset_config._serialize_json(
                value["PresetConfig"]
            )
        }
    else:
        raise SerializationError("GradualRolloutConfig: no variant present")


def _deserialize_json(data: dict) -> GradualRolloutConfig:
    if data.get("PresetConfig") is not None:
        import capo_amplifygen3.types.preset_config

        return {
            "PresetConfig": capo_amplifygen3.types.preset_config._deserialize_json(
                data["PresetConfig"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("GradualRolloutConfig: no recognized variant key")
