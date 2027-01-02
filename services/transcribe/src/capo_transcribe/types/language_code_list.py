"""Generated from Smithy shape ``com.amazonaws.transcribe#LanguageCodeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transcribe.types.language_code_item

LanguageCodeList: TypeAlias = list[
    "capo_transcribe.types.language_code_item.LanguageCodeItem"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> LanguageCodeList:
    import capo_transcribe.types.language_code_item

    out: LanguageCodeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_transcribe.types.language_code_item._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> LanguageCodeList:
    import capo_transcribe.types.language_code_item

    out: LanguageCodeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_transcribe.types.language_code_item._deserialize_cbor(item))
    return out
