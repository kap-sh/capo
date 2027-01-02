"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#SceneSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iottwinmaker.types.scene_summary

SceneSummaries: TypeAlias = list["capo_iottwinmaker.types.scene_summary.SceneSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SceneSummaries:
    import capo_iottwinmaker.types.scene_summary

    out: SceneSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iottwinmaker.types.scene_summary._deserialize_json(item))
    return out
