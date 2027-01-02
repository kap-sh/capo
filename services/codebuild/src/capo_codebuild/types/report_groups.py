"""Generated from Smithy shape ``com.amazonaws.codebuild#ReportGroups``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codebuild.types.report_group

ReportGroups: TypeAlias = list["capo_codebuild.types.report_group.ReportGroup"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ReportGroups:
    import capo_codebuild.types.report_group

    out: ReportGroups = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codebuild.types.report_group._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ReportGroups:
    import capo_codebuild.types.report_group

    out: ReportGroups = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codebuild.types.report_group._deserialize_cbor(item))
    return out
