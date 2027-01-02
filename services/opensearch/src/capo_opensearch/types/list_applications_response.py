"""Generated from Smithy shape ``com.amazonaws.opensearch#ListApplicationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.application_summaries
    import capo_opensearch.types.next_token


class ListApplicationsResponse(TypedDict, closed=True):
    application_summaries: NotRequired[
        "capo_opensearch.types.application_summaries.ApplicationSummaries"
    ]
    """<p>Summarizes OpenSearch applications, including ID, ARN, name, endpoint, status, creation time, and last update time.</p>"""
    next_token: NotRequired["capo_opensearch.types.next_token.NextToken"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListApplicationsResponse:
    out: ListApplicationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationSummaries") is not None:
        import capo_opensearch.types.application_summaries

        out["application_summaries"] = (
            capo_opensearch.types.application_summaries._deserialize_json(
                data["ApplicationSummaries"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
