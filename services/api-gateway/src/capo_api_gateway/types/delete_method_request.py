"""Generated from Smithy shape ``com.amazonaws.apigateway#DeleteMethodRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_api_gateway.types.string


class DeleteMethodRequest(TypedDict, closed=True):
    rest_api_id: "capo_api_gateway.types.string.String"
    """<p>The string identifier of the associated RestApi.</p>"""
    resource_id: "capo_api_gateway.types.string.String"
    """<p>The Resource identifier for the Method resource.</p>"""
    http_method: "capo_api_gateway.types.string.String"
    """<p>The HTTP verb of the Method resource.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteMethodRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteMethodRequest:
    out: DeleteMethodRequest = {}  # type: ignore[typeddict-item]
    if data.get("restApiId") is not None:
        out["rest_api_id"] = data["restApiId"]
    else:
        out["rest_api_id"] = ""
    if data.get("resourceId") is not None:
        out["resource_id"] = data["resourceId"]
    else:
        out["resource_id"] = ""
    if data.get("httpMethod") is not None:
        out["http_method"] = data["httpMethod"]
    else:
        out["http_method"] = ""
    return out
