"""Generated from Smithy shape ``com.amazonaws.connect#SearchEvaluationFormsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.approximate_total_count
    import capo_connect.types.evaluation_form_search_summary_list
    import capo_connect.types.next_token


class SearchEvaluationFormsResponse(TypedDict, closed=True):
    evaluation_form_search_summary_list: NotRequired[
        "capo_connect.types.evaluation_form_search_summary_list.EvaluationFormSearchSummaryList"
    ]
    """<p>Information about the returned evaluation forms.</p>"""
    next_token: NotRequired["capo_connect.types.next_token.NextToken"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""
    approximate_total_count: NotRequired[
        "capo_connect.types.approximate_total_count.ApproximateTotalCount"
    ]
    """<p>The total number of evaluation forms that matched your search query.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SearchEvaluationFormsResponse:
    out: SearchEvaluationFormsResponse = {}  # type: ignore[typeddict-item]
    if data.get("EvaluationFormSearchSummaryList") is not None:
        import capo_connect.types.evaluation_form_search_summary_list

        out["evaluation_form_search_summary_list"] = (
            capo_connect.types.evaluation_form_search_summary_list._deserialize_json(
                data["EvaluationFormSearchSummaryList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("ApproximateTotalCount") is not None:
        out["approximate_total_count"] = data["ApproximateTotalCount"]
    return out
