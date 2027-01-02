"""Generated from Smithy shape ``com.amazonaws.transcribe#SyncRedactionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transcribe.types.sync_redaction

SyncRedactionList: TypeAlias = list[
    "capo_transcribe.types.sync_redaction.SyncRedaction"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SyncRedactionList:
    import capo_transcribe.types.sync_redaction

    out: SyncRedactionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_transcribe.types.sync_redaction._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> SyncRedactionList:
    import capo_transcribe.types.sync_redaction

    out: SyncRedactionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_transcribe.types.sync_redaction._deserialize_cbor(item))
    return out
