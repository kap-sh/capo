"""Generated from Smithy shape ``com.amazonaws.forecast#ListPredictorsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_forecast.types.next_token
    import capo_forecast.types.predictors


class ListPredictorsResponse(TypedDict, closed=True):
    predictors: NotRequired["capo_forecast.types.predictors.Predictors"]
    """<p>An array of objects that summarize each predictor's properties.</p>"""
    next_token: NotRequired["capo_forecast.types.next_token.NextToken"]
    """<p>If the response is truncated, Amazon Forecast returns this token. To retrieve the next set of results, use the token in the next request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListPredictorsResponse:
    out: ListPredictorsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Predictors") is not None:
        import capo_forecast.types.predictors

        out["predictors"] = capo_forecast.types.predictors._deserialize_aws_json_1_1(
            data["Predictors"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
