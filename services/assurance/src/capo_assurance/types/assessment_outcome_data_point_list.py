"""Generated from Smithy shape ``com.amazonaws.assurance#AssessmentOutcomeDataPointList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.assessment_outcome_data_point

AssessmentOutcomeDataPointList: TypeAlias = list[
    "capo_assurance.types.assessment_outcome_data_point.AssessmentOutcomeDataPoint"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AssessmentOutcomeDataPointList) -> list:
    import capo_assurance.types.assessment_outcome_data_point

    out: list = []
    for item in value:
        out.append(
            capo_assurance.types.assessment_outcome_data_point.serialize_cbor(item)
        )
    return out


def deserialize_cbor(data: list) -> AssessmentOutcomeDataPointList:
    import capo_assurance.types.assessment_outcome_data_point

    out: AssessmentOutcomeDataPointList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_assurance.types.assessment_outcome_data_point.deserialize_cbor(item)
        )
    return out
