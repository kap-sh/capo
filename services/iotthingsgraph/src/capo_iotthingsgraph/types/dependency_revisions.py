"""Generated from Smithy shape ``com.amazonaws.iotthingsgraph#DependencyRevisions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotthingsgraph.types.dependency_revision

DependencyRevisions: TypeAlias = list[
    "capo_iotthingsgraph.types.dependency_revision.DependencyRevision"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DependencyRevisions:
    import capo_iotthingsgraph.types.dependency_revision

    out: DependencyRevisions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iotthingsgraph.types.dependency_revision._deserialize_aws_json_1_1(
                item
            )
        )
    return out
