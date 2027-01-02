"""Generated from Smithy shape ``com.amazonaws.securityagent#ArtifactMetadataList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityagent.types.artifact_metadata_item

ArtifactMetadataList: TypeAlias = list[
    "capo_securityagent.types.artifact_metadata_item.ArtifactMetadataItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ArtifactMetadataList:
    import capo_securityagent.types.artifact_metadata_item

    out: ArtifactMetadataList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityagent.types.artifact_metadata_item._deserialize_json(item)
        )
    return out
