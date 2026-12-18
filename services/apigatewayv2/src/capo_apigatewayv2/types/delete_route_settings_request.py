"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#DeleteRouteSettingsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_apigatewayv2.types.__string


class DeleteRouteSettingsRequest(TypedDict, closed=True):
    api_id: "capo_apigatewayv2.types.__string.__string"
    """<p>The API identifier.</p>"""
    route_key: "capo_apigatewayv2.types.__string.__string"
    """<p>The route key.</p>"""
    stage_name: "capo_apigatewayv2.types.__string.__string"
    """<p>The stage name. Stage names can only contain alphanumeric characters, hyphens, and underscores. Maximum length is 128 characters.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteRouteSettingsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteRouteSettingsRequest:
    out: DeleteRouteSettingsRequest = {}  # type: ignore[typeddict-item]
    if data.get("ApiId") is not None:
        out["api_id"] = data["ApiId"]
    else:
        out["api_id"] = ""
    if data.get("RouteKey") is not None:
        out["route_key"] = data["RouteKey"]
    else:
        out["route_key"] = ""
    if data.get("StageName") is not None:
        out["stage_name"] = data["StageName"]
    else:
        out["stage_name"] = ""
    return out
