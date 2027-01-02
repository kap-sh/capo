"""Generated from Smithy shape ``com.amazonaws.transcribe#SyncItemList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transcribe.types.sync_item

SyncItemList: TypeAlias = list["capo_transcribe.types.sync_item.SyncItem"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SyncItemList:
    import capo_transcribe.types.sync_item

    out: SyncItemList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_transcribe.types.sync_item._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> SyncItemList:
    import capo_transcribe.types.sync_item

    out: SyncItemList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_transcribe.types.sync_item._deserialize_cbor(item))
    return out
