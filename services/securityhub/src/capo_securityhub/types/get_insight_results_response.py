"""Generated from Smithy shape ``com.amazonaws.securityhub#GetInsightResultsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.insight_results


class GetInsightResultsResponse(TypedDict, closed=True):
    insight_results: NotRequired[
        "capo_securityhub.types.insight_results.InsightResults"
    ]
    """<p>The insight results returned by the operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetInsightResultsResponse:
    out: GetInsightResultsResponse = {}  # type: ignore[typeddict-item]
    if data.get("InsightResults") is not None:
        import capo_securityhub.types.insight_results

        out["insight_results"] = (
            capo_securityhub.types.insight_results._deserialize_json(
                data["InsightResults"]
            )
        )
    return out
