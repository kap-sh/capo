"""Generated from Smithy shape ``com.amazonaws.codestarconnections#HostList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codestar_connections.types.host

HostList: TypeAlias = list["capo_codestar_connections.types.host.Host"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> HostList:
    import capo_codestar_connections.types.host

    out: HostList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codestar_connections.types.host._deserialize_aws_json_1_0(item))
    return out
