"""Generated from Smithy shape ``com.amazonaws.apigateway#GetUsageRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_api_gateway.types.nullable_integer
    import capo_api_gateway.types.string


class GetUsageRequest(TypedDict, closed=True):
    usage_plan_id: "capo_api_gateway.types.string.String"
    """<p>The Id of the usage plan associated with the usage data.</p>"""
    key_id: NotRequired["capo_api_gateway.types.string.String"]
    """<p>The Id of the API key associated with the resultant usage data.</p>"""
    start_date: "capo_api_gateway.types.string.String"
    """<p>The starting date (e.g., 2016-01-01) of the usage data.</p>"""
    end_date: "capo_api_gateway.types.string.String"
    """<p>The ending date (e.g., 2016-12-31) of the usage data.</p>"""
    position: NotRequired["capo_api_gateway.types.string.String"]
    """<p>The current pagination position in the paged result set.</p>"""
    limit: NotRequired["capo_api_gateway.types.nullable_integer.NullableInteger"]
    """<p>The maximum number of returned results per page. The default value is 25 and the maximum value is 500.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetUsageRequest) -> dict:
    out: dict = {}
    return out
