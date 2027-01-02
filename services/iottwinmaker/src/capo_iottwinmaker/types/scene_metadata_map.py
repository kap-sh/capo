"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#SceneMetadataMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iottwinmaker.types.name
    import capo_iottwinmaker.types.scene_metadata_value

SceneMetadataMap: TypeAlias = dict[
    "capo_iottwinmaker.types.name.Name",
    "capo_iottwinmaker.types.scene_metadata_value.SceneMetadataValue",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: SceneMetadataMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_json(data: dict) -> SceneMetadataMap:
    out: SceneMetadataMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
