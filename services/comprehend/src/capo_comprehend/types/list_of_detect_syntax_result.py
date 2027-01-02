"""Generated from Smithy shape ``com.amazonaws.comprehend#ListOfDetectSyntaxResult``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_comprehend.types.batch_detect_syntax_item_result

ListOfDetectSyntaxResult: TypeAlias = list[
    "capo_comprehend.types.batch_detect_syntax_item_result.BatchDetectSyntaxItemResult"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ListOfDetectSyntaxResult:
    import capo_comprehend.types.batch_detect_syntax_item_result

    out: ListOfDetectSyntaxResult = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_comprehend.types.batch_detect_syntax_item_result._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ListOfDetectSyntaxResult:
    import capo_comprehend.types.batch_detect_syntax_item_result

    out: ListOfDetectSyntaxResult = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_comprehend.types.batch_detect_syntax_item_result._deserialize_cbor(
                item
            )
        )
    return out
