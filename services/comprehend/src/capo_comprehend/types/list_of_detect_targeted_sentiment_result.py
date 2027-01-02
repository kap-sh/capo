"""Generated from Smithy shape ``com.amazonaws.comprehend#ListOfDetectTargetedSentimentResult``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_comprehend.types.batch_detect_targeted_sentiment_item_result

ListOfDetectTargetedSentimentResult: TypeAlias = list[
    "capo_comprehend.types.batch_detect_targeted_sentiment_item_result.BatchDetectTargetedSentimentItemResult"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ListOfDetectTargetedSentimentResult:
    import capo_comprehend.types.batch_detect_targeted_sentiment_item_result

    out: ListOfDetectTargetedSentimentResult = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_comprehend.types.batch_detect_targeted_sentiment_item_result._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ListOfDetectTargetedSentimentResult:
    import capo_comprehend.types.batch_detect_targeted_sentiment_item_result

    out: ListOfDetectTargetedSentimentResult = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_comprehend.types.batch_detect_targeted_sentiment_item_result._deserialize_cbor(
                item
            )
        )
    return out
