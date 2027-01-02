"""Generated from Smithy shape ``com.amazonaws.transcribe#SyncLanguageOptions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transcribe.types.sync_language

SyncLanguageOptions: TypeAlias = list[
    "capo_transcribe.types.sync_language.SyncLanguage"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SyncLanguageOptions) -> list:
    import capo_transcribe.types.sync_language

    out: list = []
    for item in value:
        out.append(capo_transcribe.types.sync_language._serialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SyncLanguageOptions) -> list:
    import capo_transcribe.types.sync_language

    out: list = []
    for item in value:
        out.append(capo_transcribe.types.sync_language._serialize_cbor(item))
    return out
