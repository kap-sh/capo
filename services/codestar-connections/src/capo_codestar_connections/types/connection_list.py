"""Generated from Smithy shape ``com.amazonaws.codestarconnections#ConnectionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codestar_connections.types.connection

ConnectionList: TypeAlias = list[
    "capo_codestar_connections.types.connection.Connection"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ConnectionList:
    import capo_codestar_connections.types.connection

    out: ConnectionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codestar_connections.types.connection._deserialize_aws_json_1_0(item)
        )
    return out
