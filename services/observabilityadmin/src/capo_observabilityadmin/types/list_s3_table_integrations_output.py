"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#ListS3TableIntegrationsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_observabilityadmin.types.integration_summaries
    import capo_observabilityadmin.types.next_token


class ListS3TableIntegrationsOutput(TypedDict, closed=True):
    integration_summaries: NotRequired[
        "capo_observabilityadmin.types.integration_summaries.IntegrationSummaries"
    ]
    """<p>A list of S3 Table integration summaries containing key information about each integration.</p>"""
    next_token: NotRequired["capo_observabilityadmin.types.next_token.NextToken"]
    """<p>A token to resume pagination of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListS3TableIntegrationsOutput:
    out: ListS3TableIntegrationsOutput = {}  # type: ignore[typeddict-item]
    if data.get("IntegrationSummaries") is not None:
        import capo_observabilityadmin.types.integration_summaries

        out["integration_summaries"] = (
            capo_observabilityadmin.types.integration_summaries._deserialize_json(
                data["IntegrationSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
