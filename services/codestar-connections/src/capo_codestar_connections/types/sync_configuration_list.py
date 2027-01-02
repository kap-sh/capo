"""Generated from Smithy shape ``com.amazonaws.codestarconnections#SyncConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codestar_connections.types.sync_configuration

SyncConfigurationList: TypeAlias = list[
    "capo_codestar_connections.types.sync_configuration.SyncConfiguration"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> SyncConfigurationList:
    import capo_codestar_connections.types.sync_configuration

    out: SyncConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codestar_connections.types.sync_configuration._deserialize_aws_json_1_0(
                item
            )
        )
    return out
