"""Generated from Smithy shape ``com.amazonaws.directoryservice#Assessments``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_directory_service.types.assessment_summary

Assessments: TypeAlias = list[
    "capo_directory_service.types.assessment_summary.AssessmentSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Assessments:
    import capo_directory_service.types.assessment_summary

    out: Assessments = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_directory_service.types.assessment_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> Assessments:
    import capo_directory_service.types.assessment_summary

    out: Assessments = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_directory_service.types.assessment_summary._deserialize_cbor(item)
        )
    return out
