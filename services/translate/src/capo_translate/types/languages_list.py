"""Generated from Smithy shape ``com.amazonaws.translate#LanguagesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_translate.types.language

LanguagesList: TypeAlias = list["capo_translate.types.language.Language"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> LanguagesList:
    import capo_translate.types.language

    out: LanguagesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_translate.types.language._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> LanguagesList:
    import capo_translate.types.language

    out: LanguagesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_translate.types.language._deserialize_cbor(item))
    return out
