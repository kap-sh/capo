"""Generated from Smithy shape ``com.amazonaws.comprehend#EntityRecognizerSummariesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_comprehend.types.entity_recognizer_summary

EntityRecognizerSummariesList: TypeAlias = list[
    "capo_comprehend.types.entity_recognizer_summary.EntityRecognizerSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> EntityRecognizerSummariesList:
    import capo_comprehend.types.entity_recognizer_summary

    out: EntityRecognizerSummariesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_comprehend.types.entity_recognizer_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> EntityRecognizerSummariesList:
    import capo_comprehend.types.entity_recognizer_summary

    out: EntityRecognizerSummariesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_comprehend.types.entity_recognizer_summary._deserialize_cbor(item)
        )
    return out
