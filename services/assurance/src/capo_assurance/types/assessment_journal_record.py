"""Generated from Smithy shape ``com.amazonaws.assurance#AssessmentJournalRecord``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_assurance.types.assessment_phase
    import capo_assurance.types.journal_record_type


class AssessmentJournalRecord(TypedDict, closed=True):
    record_id: "str"
    """<p>The unique identifier of the journal record.</p>"""
    record_type: NotRequired[
        "capo_assurance.types.journal_record_type.JournalRecordType"
    ]
    """<p>The kind of journal record.</p>"""
    phase: NotRequired["capo_assurance.types.assessment_phase.AssessmentPhase"]
    """<p>The assessment phase the record belongs to.</p>"""
    created_at: NotRequired["datetime.datetime"]
    """<p>The timestamp when the record was created.</p>"""
    content: NotRequired["str"]
    """<p>The payload of the journal record.</p>"""
    invocation_id: NotRequired["str"]
    """<p>The identifier of the agent invocation that produced the record.</p>"""


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> AssessmentJournalRecord:
    out: AssessmentJournalRecord = {}  # type: ignore[typeddict-item]
    if data.get("recordId") is not None:
        out["record_id"] = data["recordId"]
    else:
        out["record_id"] = ""
    if data.get("recordType") is not None:
        import capo_assurance.types.journal_record_type

        out["record_type"] = capo_assurance.types.journal_record_type._deserialize_cbor(
            data["recordType"]
        )
    if data.get("phase") is not None:
        import capo_assurance.types.assessment_phase

        out["phase"] = capo_assurance.types.assessment_phase._deserialize_cbor(
            data["phase"]
        )
    if data.get("createdAt") is not None:
        import capo_assurance.types._prelude.timestamp

        out["created_at"] = capo_assurance.types._prelude.timestamp._deserialize_cbor(
            data["createdAt"]
        )
    if data.get("content") is not None:
        out["content"] = data["content"]
    if data.get("invocationId") is not None:
        out["invocation_id"] = data["invocationId"]
    return out
