"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#EndpointDisplayContentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apigatewayv2.types.__string_min1_max255
    import capo_apigatewayv2.types.__string_min1_max1024
    import capo_apigatewayv2.types.__string_min1_max32768


class EndpointDisplayContentResponse(TypedDict, closed=True):
    body: NotRequired[
        "capo_apigatewayv2.types.__string_min1_max32768.__stringMin1Max32768"
    ]
    """<p>The API documentation.</p>"""
    endpoint: NotRequired[
        "capo_apigatewayv2.types.__string_min1_max1024.__stringMin1Max1024"
    ]
    """<p>The URL to invoke your REST API.</p>"""
    operation_name: NotRequired[
        "capo_apigatewayv2.types.__string_min1_max255.__stringMin1Max255"
    ]
    """<p>The operation name.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EndpointDisplayContentResponse:
    out: EndpointDisplayContentResponse = {}  # type: ignore[typeddict-item]
    if data.get("body") is not None:
        out["body"] = data["body"]
    if data.get("endpoint") is not None:
        out["endpoint"] = data["endpoint"]
    if data.get("operationName") is not None:
        out["operation_name"] = data["operationName"]
    return out
