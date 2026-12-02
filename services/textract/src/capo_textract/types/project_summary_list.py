"""Generated from Smithy shape ``com.amazonaws.textract#ProjectSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_textract.types.project_summary

ProjectSummaryList: TypeAlias = list[
    "capo_textract.types.project_summary.ProjectSummary"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ProjectSummaryList) -> list:
    import capo_textract.types.project_summary

    out: list = []
    for item in value:
        out.append(capo_textract.types.project_summary.serialize_aws_json_1_1(item))
    return out


def deserialize_aws_json_1_1(data: list) -> ProjectSummaryList:
    import capo_textract.types.project_summary

    out: ProjectSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_textract.types.project_summary.deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ProjectSummaryList) -> list:
    import capo_textract.types.project_summary

    out: list = []
    for item in value:
        out.append(capo_textract.types.project_summary.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> ProjectSummaryList:
    import capo_textract.types.project_summary

    out: ProjectSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_textract.types.project_summary.deserialize_cbor(item))
    return out
