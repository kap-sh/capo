"""Generated from Smithy shape ``com.amazonaws.forecast#ListDatasetsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_forecast.types.datasets
    import capo_forecast.types.next_token


class ListDatasetsResponse(TypedDict, closed=True):
    datasets: NotRequired["capo_forecast.types.datasets.Datasets"]
    """<p>An array of objects that summarize each dataset's properties.</p>"""
    next_token: NotRequired["capo_forecast.types.next_token.NextToken"]
    """<p>If the response is truncated, Amazon Forecast returns this token. To retrieve the next set of results, use the token in the next request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListDatasetsResponse:
    out: ListDatasetsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Datasets") is not None:
        import capo_forecast.types.datasets

        out["datasets"] = capo_forecast.types.datasets._deserialize_aws_json_1_1(
            data["Datasets"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
