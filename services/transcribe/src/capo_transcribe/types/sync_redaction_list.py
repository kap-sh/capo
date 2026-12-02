"""Generated from Smithy shape ``com.amazonaws.transcribe#SyncRedactionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transcribe.types.sync_redaction

SyncRedactionList: TypeAlias = list[
    "capo_transcribe.types.sync_redaction.SyncRedaction"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SyncRedactionList) -> list:
    import capo_transcribe.types.sync_redaction

    out: list = []
    for item in value:
        out.append(capo_transcribe.types.sync_redaction.serialize_aws_json_1_1(item))
    return out


def deserialize_aws_json_1_1(data: list) -> SyncRedactionList:
    import capo_transcribe.types.sync_redaction

    out: SyncRedactionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_transcribe.types.sync_redaction.deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SyncRedactionList) -> list:
    import capo_transcribe.types.sync_redaction

    out: list = []
    for item in value:
        out.append(capo_transcribe.types.sync_redaction.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> SyncRedactionList:
    import capo_transcribe.types.sync_redaction

    out: SyncRedactionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_transcribe.types.sync_redaction.deserialize_cbor(item))
    return out
