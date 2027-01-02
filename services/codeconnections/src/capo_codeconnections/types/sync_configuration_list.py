"""Generated from Smithy shape ``com.amazonaws.codeconnections#SyncConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codeconnections.types.sync_configuration

SyncConfigurationList: TypeAlias = list[
    "capo_codeconnections.types.sync_configuration.SyncConfiguration"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> SyncConfigurationList:
    import capo_codeconnections.types.sync_configuration

    out: SyncConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codeconnections.types.sync_configuration._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> SyncConfigurationList:
    import capo_codeconnections.types.sync_configuration

    out: SyncConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codeconnections.types.sync_configuration._deserialize_cbor(item)
        )
    return out
