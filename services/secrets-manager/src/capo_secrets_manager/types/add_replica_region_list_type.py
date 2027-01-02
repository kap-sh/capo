"""Generated from Smithy shape ``com.amazonaws.secretsmanager#AddReplicaRegionListType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_secrets_manager.types.replica_region_type

AddReplicaRegionListType: TypeAlias = list[
    "capo_secrets_manager.types.replica_region_type.ReplicaRegionType"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AddReplicaRegionListType) -> list:
    import capo_secrets_manager.types.replica_region_type

    out: list = []
    for item in value:
        out.append(
            capo_secrets_manager.types.replica_region_type._serialize_aws_json_1_1(item)
        )
    return out
