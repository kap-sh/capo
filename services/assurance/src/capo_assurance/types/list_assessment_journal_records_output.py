"""Generated from Smithy shape ``com.amazonaws.assurance#ListAssessmentJournalRecordsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.assessment_journal_record_list
    import capo_assurance.types.pagination_token


class ListAssessmentJournalRecordsOutput(TypedDict, closed=True):
    records: "capo_assurance.types.assessment_journal_record_list.AssessmentJournalRecordList"
    """<p>The list of assessment journal records.</p>"""
    next_token: NotRequired["capo_assurance.types.pagination_token.PaginationToken"]
    """<p>The pagination token returned by a previous request. Use it to retrieve the next page of results. If the value is null, there are no more results to return.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListAssessmentJournalRecordsOutput) -> dict:
    out: dict = {}
    import capo_assurance.types.assessment_journal_record_list

    out["records"] = capo_assurance.types.assessment_journal_record_list.serialize_cbor(
        value["records"]
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListAssessmentJournalRecordsOutput:
    out: ListAssessmentJournalRecordsOutput = {}  # type: ignore[typeddict-item]
    if data.get("records") is not None:
        import capo_assurance.types.assessment_journal_record_list

        out["records"] = (
            capo_assurance.types.assessment_journal_record_list.deserialize_cbor(
                data["records"]
            )
        )
    else:
        out["records"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
