"""Generated from Smithy shape ``com.amazonaws.forecast#ListExplainabilityExportsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_forecast.types.explainability_exports
    import capo_forecast.types.next_token


class ListExplainabilityExportsResponse(TypedDict, closed=True):
    explainability_exports: NotRequired[
        "capo_forecast.types.explainability_exports.ExplainabilityExports"
    ]
    """<p>An array of objects that summarize the properties of each Explainability export.</p>"""
    next_token: NotRequired["capo_forecast.types.next_token.NextToken"]
    """<p>Returns this token if the response is truncated. To retrieve the next set of results, use the token in the next request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListExplainabilityExportsResponse:
    out: ListExplainabilityExportsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ExplainabilityExports") is not None:
        import capo_forecast.types.explainability_exports

        out["explainability_exports"] = (
            capo_forecast.types.explainability_exports._deserialize_aws_json_1_1(
                data["ExplainabilityExports"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
