"""Generated from Smithy shape ``com.amazonaws.macie2#__listOfResourceProfileArtifact``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_macie2.types.resource_profile_artifact

__listOfResourceProfileArtifact: TypeAlias = list[
    "capo_macie2.types.resource_profile_artifact.ResourceProfileArtifact"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfResourceProfileArtifact:
    import capo_macie2.types.resource_profile_artifact

    out: __listOfResourceProfileArtifact = []
    for item in data:
        if item is None:
            continue
        out.append(capo_macie2.types.resource_profile_artifact._deserialize_json(item))
    return out
