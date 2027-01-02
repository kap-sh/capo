"""Generated from Smithy shape ``com.amazonaws.directoryservice#AssessmentReports``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_directory_service.types.assessment_report

AssessmentReports: TypeAlias = list[
    "capo_directory_service.types.assessment_report.AssessmentReport"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AssessmentReports:
    import capo_directory_service.types.assessment_report

    out: AssessmentReports = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_directory_service.types.assessment_report._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AssessmentReports:
    import capo_directory_service.types.assessment_report

    out: AssessmentReports = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_directory_service.types.assessment_report._deserialize_cbor(item)
        )
    return out
