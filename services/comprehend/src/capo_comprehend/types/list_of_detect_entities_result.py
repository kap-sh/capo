"""Generated from Smithy shape ``com.amazonaws.comprehend#ListOfDetectEntitiesResult``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_comprehend.types.batch_detect_entities_item_result

ListOfDetectEntitiesResult: TypeAlias = list[
    "capo_comprehend.types.batch_detect_entities_item_result.BatchDetectEntitiesItemResult"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ListOfDetectEntitiesResult:
    import capo_comprehend.types.batch_detect_entities_item_result

    out: ListOfDetectEntitiesResult = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_comprehend.types.batch_detect_entities_item_result._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ListOfDetectEntitiesResult:
    import capo_comprehend.types.batch_detect_entities_item_result

    out: ListOfDetectEntitiesResult = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_comprehend.types.batch_detect_entities_item_result._deserialize_cbor(
                item
            )
        )
    return out
