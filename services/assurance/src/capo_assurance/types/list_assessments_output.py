"""Generated from Smithy shape ``com.amazonaws.assurance#ListAssessmentsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.assessment_summary_list
    import capo_assurance.types.pagination_token


class ListAssessmentsOutput(TypedDict, closed=True):
    assessments: "capo_assurance.types.assessment_summary_list.AssessmentSummaryList"
    """<p>The list of assessment summaries.</p>"""
    next_token: NotRequired["capo_assurance.types.pagination_token.PaginationToken"]
    """<p>The pagination token returned by a previous request. Use it to retrieve the next page of results. If the value is null, there are no more results to return.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListAssessmentsOutput) -> dict:
    out: dict = {}
    import capo_assurance.types.assessment_summary_list

    out["assessments"] = capo_assurance.types.assessment_summary_list.serialize_cbor(
        value["assessments"]
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListAssessmentsOutput:
    out: ListAssessmentsOutput = {}  # type: ignore[typeddict-item]
    if data.get("assessments") is not None:
        import capo_assurance.types.assessment_summary_list

        out["assessments"] = (
            capo_assurance.types.assessment_summary_list.deserialize_cbor(
                data["assessments"]
            )
        )
    else:
        out["assessments"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
