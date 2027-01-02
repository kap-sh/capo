"""Generated from Smithy shape ``com.amazonaws.directoryservice#AssessmentValidations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_directory_service.types.assessment_validation

AssessmentValidations: TypeAlias = list[
    "capo_directory_service.types.assessment_validation.AssessmentValidation"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AssessmentValidations:
    import capo_directory_service.types.assessment_validation

    out: AssessmentValidations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_directory_service.types.assessment_validation._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AssessmentValidations:
    import capo_directory_service.types.assessment_validation

    out: AssessmentValidations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_directory_service.types.assessment_validation._deserialize_cbor(item)
        )
    return out
