"""Generated from Smithy shape ``com.amazonaws.comprehend#ListOfDetectKeyPhrasesResult``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_comprehend.types.batch_detect_key_phrases_item_result

ListOfDetectKeyPhrasesResult: TypeAlias = list[
    "capo_comprehend.types.batch_detect_key_phrases_item_result.BatchDetectKeyPhrasesItemResult"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ListOfDetectKeyPhrasesResult:
    import capo_comprehend.types.batch_detect_key_phrases_item_result

    out: ListOfDetectKeyPhrasesResult = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_comprehend.types.batch_detect_key_phrases_item_result._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ListOfDetectKeyPhrasesResult:
    import capo_comprehend.types.batch_detect_key_phrases_item_result

    out: ListOfDetectKeyPhrasesResult = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_comprehend.types.batch_detect_key_phrases_item_result._deserialize_cbor(
                item
            )
        )
    return out
