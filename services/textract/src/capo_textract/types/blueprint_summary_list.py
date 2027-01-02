"""Generated from Smithy shape ``com.amazonaws.textract#BlueprintSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_textract.types.blueprint_summary

BlueprintSummaryList: TypeAlias = list[
    "capo_textract.types.blueprint_summary.BlueprintSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> BlueprintSummaryList:
    import capo_textract.types.blueprint_summary

    out: BlueprintSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_textract.types.blueprint_summary._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> BlueprintSummaryList:
    import capo_textract.types.blueprint_summary

    out: BlueprintSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_textract.types.blueprint_summary._deserialize_cbor(item))
    return out
