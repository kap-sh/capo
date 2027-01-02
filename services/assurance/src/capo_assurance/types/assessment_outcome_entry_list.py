"""Generated from Smithy shape ``com.amazonaws.assurance#AssessmentOutcomeEntryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.assessment_outcome_entry

AssessmentOutcomeEntryList: TypeAlias = list[
    "capo_assurance.types.assessment_outcome_entry.AssessmentOutcomeEntry"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AssessmentOutcomeEntryList:
    import capo_assurance.types.assessment_outcome_entry

    out: AssessmentOutcomeEntryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_assurance.types.assessment_outcome_entry._deserialize_cbor(item)
        )
    return out
