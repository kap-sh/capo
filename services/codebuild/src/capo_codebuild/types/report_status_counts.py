"""Generated from Smithy shape ``com.amazonaws.codebuild#ReportStatusCounts``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codebuild.types.string
    import capo_codebuild.types.wrapper_int

ReportStatusCounts: TypeAlias = dict[
    "capo_codebuild.types.string.String", "capo_codebuild.types.wrapper_int.WrapperInt"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ReportStatusCounts:
    out: ReportStatusCounts = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ReportStatusCounts:
    out: ReportStatusCounts = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
