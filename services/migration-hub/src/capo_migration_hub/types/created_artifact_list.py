"""Generated from Smithy shape ``com.amazonaws.migrationhub#CreatedArtifactList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_migration_hub.types.created_artifact

CreatedArtifactList: TypeAlias = list[
    "capo_migration_hub.types.created_artifact.CreatedArtifact"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CreatedArtifactList:
    import capo_migration_hub.types.created_artifact

    out: CreatedArtifactList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_migration_hub.types.created_artifact._deserialize_aws_json_1_1(item)
        )
    return out
