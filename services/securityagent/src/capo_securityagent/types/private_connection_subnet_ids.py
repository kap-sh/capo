"""Generated from Smithy shape ``com.amazonaws.securityagent#PrivateConnectionSubnetIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityagent.types.private_connection_subnet_id

PrivateConnectionSubnetIds: TypeAlias = list[
    "capo_securityagent.types.private_connection_subnet_id.PrivateConnectionSubnetId"
]


# --- restJson1 ser/de ---
def _serialize_json(value: PrivateConnectionSubnetIds) -> list:
    return list(value)
