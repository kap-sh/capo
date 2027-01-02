"""Generated from Smithy shape ``com.amazonaws.neptunegraph#SecurityGroupIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_neptune_graph.types.security_group_id

SecurityGroupIds: TypeAlias = list[
    "capo_neptune_graph.types.security_group_id.SecurityGroupId"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SecurityGroupIds) -> list:
    return list(value)
