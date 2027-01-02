"""Generated from Smithy shape ``com.amazonaws.synthetics#SecurityGroupIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_synthetics.types.security_group_id

SecurityGroupIds: TypeAlias = list[
    "capo_synthetics.types.security_group_id.SecurityGroupId"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SecurityGroupIds) -> list:
    return list(value)


def _deserialize_json(data: list) -> SecurityGroupIds:
    return [item for item in data if item is not None]
