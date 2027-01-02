"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#ListAssessmentsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.assessment_summary_list
    import capo_marketplace_catalog.types.next_token


class ListAssessmentsResponse(TypedDict, closed=True):
    assessment_summary_list: NotRequired[
        "capo_marketplace_catalog.types.assessment_summary_list.AssessmentSummaryList"
    ]
    """<p>An array of <code>AssessmentSummary</code> objects.</p>"""
    next_token: NotRequired["capo_marketplace_catalog.types.next_token.NextToken"]
    """<p>The value of the next token, if it exists. <code>null</code> if there are no more results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListAssessmentsResponse:
    out: ListAssessmentsResponse = {}  # type: ignore[typeddict-item]
    if data.get("AssessmentSummaryList") is not None:
        import capo_marketplace_catalog.types.assessment_summary_list

        out["assessment_summary_list"] = (
            capo_marketplace_catalog.types.assessment_summary_list._deserialize_json(
                data["AssessmentSummaryList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
