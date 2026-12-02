"""Generated from Smithy shape ``com.amazonaws.textract#BlueprintSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_textract.types.blueprint_summary

BlueprintSummaryList: TypeAlias = list[
    "capo_textract.types.blueprint_summary.BlueprintSummary"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: BlueprintSummaryList) -> list:
    import capo_textract.types.blueprint_summary

    out: list = []
    for item in value:
        out.append(capo_textract.types.blueprint_summary.serialize_aws_json_1_1(item))
    return out


def deserialize_aws_json_1_1(data: list) -> BlueprintSummaryList:
    import capo_textract.types.blueprint_summary

    out: BlueprintSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_textract.types.blueprint_summary.deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: BlueprintSummaryList) -> list:
    import capo_textract.types.blueprint_summary

    out: list = []
    for item in value:
        out.append(capo_textract.types.blueprint_summary.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> BlueprintSummaryList:
    import capo_textract.types.blueprint_summary

    out: BlueprintSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_textract.types.blueprint_summary.deserialize_cbor(item))
    return out
