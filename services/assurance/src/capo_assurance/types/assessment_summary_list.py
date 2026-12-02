"""Generated from Smithy shape ``com.amazonaws.assurance#AssessmentSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.assessment_summary

AssessmentSummaryList: TypeAlias = list[
    "capo_assurance.types.assessment_summary.AssessmentSummary"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AssessmentSummaryList) -> list:
    import capo_assurance.types.assessment_summary

    out: list = []
    for item in value:
        out.append(capo_assurance.types.assessment_summary.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> AssessmentSummaryList:
    import capo_assurance.types.assessment_summary

    out: AssessmentSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_assurance.types.assessment_summary.deserialize_cbor(item))
    return out
