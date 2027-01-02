"""Generated from Smithy shape ``com.amazonaws.sagemaker#UltraServers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.ultra_server

UltraServers: TypeAlias = list["capo_sagemaker.types.ultra_server.UltraServer"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> UltraServers:
    import capo_sagemaker.types.ultra_server

    out: UltraServers = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sagemaker.types.ultra_server._deserialize_aws_json_1_1(item))
    return out
