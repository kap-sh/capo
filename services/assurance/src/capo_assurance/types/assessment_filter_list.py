"""Generated from Smithy shape ``com.amazonaws.assurance#AssessmentFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.assessment_filter

AssessmentFilterList: TypeAlias = list[
    "capo_assurance.types.assessment_filter.AssessmentFilter"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AssessmentFilterList) -> list:
    import capo_assurance.types.assessment_filter

    out: list = []
    for item in value:
        out.append(capo_assurance.types.assessment_filter.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> AssessmentFilterList:
    import capo_assurance.types.assessment_filter

    out: AssessmentFilterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_assurance.types.assessment_filter.deserialize_cbor(item))
    return out
