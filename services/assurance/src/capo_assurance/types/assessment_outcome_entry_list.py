"""Generated from Smithy shape ``com.amazonaws.assurance#AssessmentOutcomeEntryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.assessment_outcome_entry

AssessmentOutcomeEntryList: TypeAlias = list[
    "capo_assurance.types.assessment_outcome_entry.AssessmentOutcomeEntry"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AssessmentOutcomeEntryList) -> list:
    import capo_assurance.types.assessment_outcome_entry

    out: list = []
    for item in value:
        out.append(capo_assurance.types.assessment_outcome_entry.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> AssessmentOutcomeEntryList:
    import capo_assurance.types.assessment_outcome_entry

    out: AssessmentOutcomeEntryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_assurance.types.assessment_outcome_entry.deserialize_cbor(item))
    return out
