"""Generated from Smithy shape ``com.amazonaws.transcribe#SyncLanguageCodeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transcribe.types.sync_language_code_item

SyncLanguageCodeList: TypeAlias = list[
    "capo_transcribe.types.sync_language_code_item.SyncLanguageCodeItem"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SyncLanguageCodeList:
    import capo_transcribe.types.sync_language_code_item

    out: SyncLanguageCodeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_transcribe.types.sync_language_code_item._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> SyncLanguageCodeList:
    import capo_transcribe.types.sync_language_code_item

    out: SyncLanguageCodeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_transcribe.types.sync_language_code_item._deserialize_cbor(item)
        )
    return out
