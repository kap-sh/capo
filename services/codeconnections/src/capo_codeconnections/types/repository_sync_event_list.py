"""Generated from Smithy shape ``com.amazonaws.codeconnections#RepositorySyncEventList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codeconnections.types.repository_sync_event

RepositorySyncEventList: TypeAlias = list[
    "capo_codeconnections.types.repository_sync_event.RepositorySyncEvent"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> RepositorySyncEventList:
    import capo_codeconnections.types.repository_sync_event

    out: RepositorySyncEventList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codeconnections.types.repository_sync_event._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> RepositorySyncEventList:
    import capo_codeconnections.types.repository_sync_event

    out: RepositorySyncEventList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codeconnections.types.repository_sync_event._deserialize_cbor(item)
        )
    return out
