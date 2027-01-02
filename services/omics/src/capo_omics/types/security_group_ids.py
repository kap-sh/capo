"""Generated from Smithy shape ``com.amazonaws.omics#SecurityGroupIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_omics.types.security_group_id

SecurityGroupIds: TypeAlias = list["capo_omics.types.security_group_id.SecurityGroupId"]


# --- restJson1 ser/de ---
def _serialize_json(value: SecurityGroupIds) -> list:
    return list(value)


def _deserialize_json(data: list) -> SecurityGroupIds:
    return [item for item in data if item is not None]
