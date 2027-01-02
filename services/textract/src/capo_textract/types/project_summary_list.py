"""Generated from Smithy shape ``com.amazonaws.textract#ProjectSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_textract.types.project_summary

ProjectSummaryList: TypeAlias = list[
    "capo_textract.types.project_summary.ProjectSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ProjectSummaryList:
    import capo_textract.types.project_summary

    out: ProjectSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_textract.types.project_summary._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ProjectSummaryList:
    import capo_textract.types.project_summary

    out: ProjectSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_textract.types.project_summary._deserialize_cbor(item))
    return out
