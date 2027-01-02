"""Generated from Smithy shape ``com.amazonaws.mgn#ReplicationServersSecurityGroupsIDs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.security_group_id

ReplicationServersSecurityGroupsIDs: TypeAlias = list[
    "capo_mgn.types.security_group_id.SecurityGroupID"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ReplicationServersSecurityGroupsIDs) -> list:
    return list(value)


def _deserialize_json(data: list) -> ReplicationServersSecurityGroupsIDs:
    return [item for item in data if item is not None]
