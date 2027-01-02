"""Generated from Smithy shape ``com.amazonaws.assurance#AssessmentFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.assessment_filter

AssessmentFilterList: TypeAlias = list[
    "capo_assurance.types.assessment_filter.AssessmentFilter"
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AssessmentFilterList) -> list:
    import capo_assurance.types.assessment_filter

    out: list = []
    for item in value:
        out.append(capo_assurance.types.assessment_filter._serialize_cbor(item))
    return out
