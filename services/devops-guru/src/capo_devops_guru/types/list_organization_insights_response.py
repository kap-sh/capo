"""Generated from Smithy shape ``com.amazonaws.devopsguru#ListOrganizationInsightsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_guru.types.proactive_organization_insights
    import capo_devops_guru.types.reactive_organization_insights
    import capo_devops_guru.types.uuid_next_token


class ListOrganizationInsightsResponse(TypedDict, closed=True):
    proactive_insights: NotRequired[
        "capo_devops_guru.types.proactive_organization_insights.ProactiveOrganizationInsights"
    ]
    """<p>An integer that specifies the number of open proactive insights in your Amazon Web Services account.</p>"""
    reactive_insights: NotRequired[
        "capo_devops_guru.types.reactive_organization_insights.ReactiveOrganizationInsights"
    ]
    """<p>An integer that specifies the number of open reactive insights in your Amazon Web Services account.</p>"""
    next_token: NotRequired["capo_devops_guru.types.uuid_next_token.UuidNextToken"]
    """<p>The pagination token to use to retrieve the next page of results for this operation. If there are no more pages, this value is null.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListOrganizationInsightsResponse:
    out: ListOrganizationInsightsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ProactiveInsights") is not None:
        import capo_devops_guru.types.proactive_organization_insights

        out["proactive_insights"] = (
            capo_devops_guru.types.proactive_organization_insights._deserialize_json(
                data["ProactiveInsights"]
            )
        )
    if data.get("ReactiveInsights") is not None:
        import capo_devops_guru.types.reactive_organization_insights

        out["reactive_insights"] = (
            capo_devops_guru.types.reactive_organization_insights._deserialize_json(
                data["ReactiveInsights"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
