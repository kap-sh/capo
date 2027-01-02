"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#DataArtifactList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.data_artifact

DataArtifactList: TypeAlias = list[
    "capo_marketplace_discovery.types.data_artifact.DataArtifact"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DataArtifactList:
    import capo_marketplace_discovery.types.data_artifact

    out: DataArtifactList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.data_artifact._deserialize_json(item)
        )
    return out
