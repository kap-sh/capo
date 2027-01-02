"""Generated from Smithy shape ``com.amazonaws.codebuild#ReportCodeCoverageSortByType``."""

from typing import Literal, TypeAlias

ReportCodeCoverageSortByType: TypeAlias = Literal[
    "LINE_COVERAGE_PERCENTAGE",
    "FILE_PATH",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ReportCodeCoverageSortByType) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ReportCodeCoverageSortByType) -> str:
    return value
