"""Generated from Smithy shape ``com.amazonaws.keyspaces#ReplicationGroupStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_keyspaces.types.replication_group_status

ReplicationGroupStatusList: TypeAlias = list[
    "capo_keyspaces.types.replication_group_status.ReplicationGroupStatus"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ReplicationGroupStatusList:
    import capo_keyspaces.types.replication_group_status

    out: ReplicationGroupStatusList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_keyspaces.types.replication_group_status._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ReplicationGroupStatusList:
    import capo_keyspaces.types.replication_group_status

    out: ReplicationGroupStatusList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_keyspaces.types.replication_group_status._deserialize_cbor(item)
        )
    return out
