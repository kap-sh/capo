"""Generated from Smithy shape ``com.amazonaws.opensearch#InstanceRoleList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearch.types.instance_role

InstanceRoleList: TypeAlias = list["capo_opensearch.types.instance_role.InstanceRole"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> InstanceRoleList:
    return [item for item in data if item is not None]
