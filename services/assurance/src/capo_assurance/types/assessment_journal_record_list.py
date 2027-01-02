"""Generated from Smithy shape ``com.amazonaws.assurance#AssessmentJournalRecordList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.assessment_journal_record

AssessmentJournalRecordList: TypeAlias = list[
    "capo_assurance.types.assessment_journal_record.AssessmentJournalRecord"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AssessmentJournalRecordList:
    import capo_assurance.types.assessment_journal_record

    out: AssessmentJournalRecordList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_assurance.types.assessment_journal_record._deserialize_cbor(item)
        )
    return out
