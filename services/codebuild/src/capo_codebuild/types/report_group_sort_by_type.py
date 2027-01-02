"""Generated from Smithy shape ``com.amazonaws.codebuild#ReportGroupSortByType``."""

from typing import Literal, TypeAlias

ReportGroupSortByType: TypeAlias = Literal[
    "NAME",
    "CREATED_TIME",
    "LAST_MODIFIED_TIME",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ReportGroupSortByType) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ReportGroupSortByType) -> str:
    return value
