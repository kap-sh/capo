"""Generated from Smithy shape ``com.amazonaws.apigateway#GetUsagePlanKeysRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_api_gateway.types.nullable_integer
    import capo_api_gateway.types.string


class GetUsagePlanKeysRequest(TypedDict, closed=True):
    usage_plan_id: "capo_api_gateway.types.string.String"
    """<p>The Id of the UsagePlan resource representing the usage plan containing the to-be-retrieved UsagePlanKey resource representing a plan customer.</p>"""
    position: NotRequired["capo_api_gateway.types.string.String"]
    """<p>The current pagination position in the paged result set.</p>"""
    limit: NotRequired["capo_api_gateway.types.nullable_integer.NullableInteger"]
    """<p>The maximum number of returned results per page. The default value is 25 and the maximum value is 500.</p>"""
    name_query: NotRequired["capo_api_gateway.types.string.String"]
    """<p>A query parameter specifying the name of the to-be-returned usage plan keys.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetUsagePlanKeysRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetUsagePlanKeysRequest:
    out: GetUsagePlanKeysRequest = {}  # type: ignore[typeddict-item]
    if data.get("usagePlanId") is not None:
        out["usage_plan_id"] = data["usagePlanId"]
    else:
        out["usage_plan_id"] = ""
    if data.get("position") is not None:
        out["position"] = data["position"]
    if data.get("limit") is not None:
        out["limit"] = data["limit"]
    if data.get("nameQuery") is not None:
        out["name_query"] = data["nameQuery"]
    return out
