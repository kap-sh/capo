"""Generated from Smithy shape ``com.amazonaws.ecr#ImageReplicationStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecr.types.image_replication_status

ImageReplicationStatusList: TypeAlias = list[
    "capo_ecr.types.image_replication_status.ImageReplicationStatus"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ImageReplicationStatusList:
    import capo_ecr.types.image_replication_status

    out: ImageReplicationStatusList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ecr.types.image_replication_status._deserialize_aws_json_1_1(item)
        )
    return out
