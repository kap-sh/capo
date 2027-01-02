"""Generated from Smithy shape ``com.amazonaws.comprehend#ListOfKeyPhrases``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_comprehend.types.key_phrase

ListOfKeyPhrases: TypeAlias = list["capo_comprehend.types.key_phrase.KeyPhrase"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ListOfKeyPhrases:
    import capo_comprehend.types.key_phrase

    out: ListOfKeyPhrases = []
    for item in data:
        if item is None:
            continue
        out.append(capo_comprehend.types.key_phrase._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ListOfKeyPhrases:
    import capo_comprehend.types.key_phrase

    out: ListOfKeyPhrases = []
    for item in data:
        if item is None:
            continue
        out.append(capo_comprehend.types.key_phrase._deserialize_cbor(item))
    return out
