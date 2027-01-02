"""Generated from Smithy shape ``com.amazonaws.comprehend#ListOfDetectDominantLanguageResult``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_comprehend.types.batch_detect_dominant_language_item_result

ListOfDetectDominantLanguageResult: TypeAlias = list[
    "capo_comprehend.types.batch_detect_dominant_language_item_result.BatchDetectDominantLanguageItemResult"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ListOfDetectDominantLanguageResult:
    import capo_comprehend.types.batch_detect_dominant_language_item_result

    out: ListOfDetectDominantLanguageResult = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_comprehend.types.batch_detect_dominant_language_item_result._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ListOfDetectDominantLanguageResult:
    import capo_comprehend.types.batch_detect_dominant_language_item_result

    out: ListOfDetectDominantLanguageResult = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_comprehend.types.batch_detect_dominant_language_item_result._deserialize_cbor(
                item
            )
        )
    return out
