"""Generated from Smithy shape ``com.amazonaws.costexplorer#ListSavingsPlansPurchaseRecommendationGenerationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.generation_summary_list
    import capo_cost_explorer.types.next_page_token


class ListSavingsPlansPurchaseRecommendationGenerationResponse(TypedDict, closed=True):
    generation_summary_list: NotRequired[
        "capo_cost_explorer.types.generation_summary_list.GenerationSummaryList"
    ]
    """<p>The list of historical recommendation generations.</p>"""
    next_page_token: NotRequired[
        "capo_cost_explorer.types.next_page_token.NextPageToken"
    ]
    """<p>The token to retrieve the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> ListSavingsPlansPurchaseRecommendationGenerationResponse:
    out: ListSavingsPlansPurchaseRecommendationGenerationResponse = {}  # type: ignore[typeddict-item]
    if data.get("GenerationSummaryList") is not None:
        import capo_cost_explorer.types.generation_summary_list

        out["generation_summary_list"] = (
            capo_cost_explorer.types.generation_summary_list._deserialize_aws_json_1_1(
                data["GenerationSummaryList"]
            )
        )
    if data.get("NextPageToken") is not None:
        out["next_page_token"] = data["NextPageToken"]
    return out
