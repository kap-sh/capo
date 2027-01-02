"""Generated from Smithy shape ``com.amazonaws.forecast#ListWhatIfForecastExportsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_forecast.types.next_token
    import capo_forecast.types.what_if_forecast_exports


class ListWhatIfForecastExportsResponse(TypedDict, closed=True):
    what_if_forecast_exports: NotRequired[
        "capo_forecast.types.what_if_forecast_exports.WhatIfForecastExports"
    ]
    """<p>An array of <code>WhatIfForecastExports</code> objects that describe the matched forecast exports.</p>"""
    next_token: NotRequired["capo_forecast.types.next_token.NextToken"]
    """<p>If the response is truncated, Forecast returns this token. To retrieve the next set of results, use the token in the next request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListWhatIfForecastExportsResponse:
    out: ListWhatIfForecastExportsResponse = {}  # type: ignore[typeddict-item]
    if data.get("WhatIfForecastExports") is not None:
        import capo_forecast.types.what_if_forecast_exports

        out["what_if_forecast_exports"] = (
            capo_forecast.types.what_if_forecast_exports._deserialize_aws_json_1_1(
                data["WhatIfForecastExports"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
