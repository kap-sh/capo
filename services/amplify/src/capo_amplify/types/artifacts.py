"""Generated from Smithy shape ``com.amazonaws.amplify#Artifacts``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplify.types.artifact

Artifacts: TypeAlias = list["capo_amplify.types.artifact.Artifact"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Artifacts:
    import capo_amplify.types.artifact

    out: Artifacts = []
    for item in data:
        if item is None:
            continue
        out.append(capo_amplify.types.artifact._deserialize_json(item))
    return out
