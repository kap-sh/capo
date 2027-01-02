"""Generated from Smithy shape ``com.amazonaws.efs#SecurityGroups``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_efs.types.security_group

SecurityGroups: TypeAlias = list["capo_efs.types.security_group.SecurityGroup"]


# --- restJson1 ser/de ---
def _serialize_json(value: SecurityGroups) -> list:
    return list(value)


def _deserialize_json(data: list) -> SecurityGroups:
    return [item for item in data if item is not None]
