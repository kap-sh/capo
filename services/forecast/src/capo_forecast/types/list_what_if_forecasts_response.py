"""Generated from Smithy shape ``com.amazonaws.forecast#ListWhatIfForecastsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_forecast.types.next_token
    import capo_forecast.types.what_if_forecasts


class ListWhatIfForecastsResponse(TypedDict, closed=True):
    what_if_forecasts: NotRequired[
        "capo_forecast.types.what_if_forecasts.WhatIfForecasts"
    ]
    """<p>An array of <code>WhatIfForecasts</code> objects that describe the matched forecasts.</p>"""
    next_token: NotRequired["capo_forecast.types.next_token.NextToken"]
    """<p>If the result of the previous request was truncated, the response includes a <code>NextToken</code>. To retrieve the next set of results, use the token in the next request. Tokens expire after 24 hours.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListWhatIfForecastsResponse:
    out: ListWhatIfForecastsResponse = {}  # type: ignore[typeddict-item]
    if data.get("WhatIfForecasts") is not None:
        import capo_forecast.types.what_if_forecasts

        out["what_if_forecasts"] = (
            capo_forecast.types.what_if_forecasts._deserialize_aws_json_1_1(
                data["WhatIfForecasts"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
