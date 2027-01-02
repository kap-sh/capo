"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#GeneratedSceneMetadataMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iottwinmaker.types.name
    import capo_iottwinmaker.types.scene_metadata_value

GeneratedSceneMetadataMap: TypeAlias = dict[
    "capo_iottwinmaker.types.name.Name",
    "capo_iottwinmaker.types.scene_metadata_value.SceneMetadataValue",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GeneratedSceneMetadataMap:
    out: GeneratedSceneMetadataMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
