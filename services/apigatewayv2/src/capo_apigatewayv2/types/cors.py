"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#Cors``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apigatewayv2.types.__boolean
    import capo_apigatewayv2.types.cors_header_list
    import capo_apigatewayv2.types.cors_method_list
    import capo_apigatewayv2.types.cors_origin_list
    import capo_apigatewayv2.types.integer_with_length_between_minus1_and86400


class Cors(TypedDict, closed=True):
    allow_credentials: NotRequired["capo_apigatewayv2.types.__boolean.__boolean"]
    """<p>Specifies whether credentials are included in the CORS request. Supported only for HTTP APIs.</p>"""
    allow_headers: NotRequired[
        "capo_apigatewayv2.types.cors_header_list.CorsHeaderList"
    ]
    """<p>Represents a collection of allowed headers. Supported only for HTTP APIs.</p>"""
    allow_methods: NotRequired[
        "capo_apigatewayv2.types.cors_method_list.CorsMethodList"
    ]
    """<p>Represents a collection of allowed HTTP methods. Supported only for HTTP APIs.</p>"""
    allow_origins: NotRequired[
        "capo_apigatewayv2.types.cors_origin_list.CorsOriginList"
    ]
    """<p>Represents a collection of allowed origins. Supported only for HTTP APIs.</p>"""
    expose_headers: NotRequired[
        "capo_apigatewayv2.types.cors_header_list.CorsHeaderList"
    ]
    """<p>Represents a collection of exposed headers. Supported only for HTTP APIs.</p>"""
    max_age: NotRequired[
        "capo_apigatewayv2.types.integer_with_length_between_minus1_and86400.IntegerWithLengthBetweenMinus1And86400"
    ]
    """<p>The number of seconds that the browser should cache preflight request results. Supported only for HTTP APIs.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Cors) -> dict:
    out: dict = {}
    if "allow_credentials" in value:
        out["allowCredentials"] = value["allow_credentials"]
    if "allow_headers" in value:
        import capo_apigatewayv2.types.cors_header_list

        out["allowHeaders"] = capo_apigatewayv2.types.cors_header_list._serialize_json(
            value["allow_headers"]
        )
    if "allow_methods" in value:
        import capo_apigatewayv2.types.cors_method_list

        out["allowMethods"] = capo_apigatewayv2.types.cors_method_list._serialize_json(
            value["allow_methods"]
        )
    if "allow_origins" in value:
        import capo_apigatewayv2.types.cors_origin_list

        out["allowOrigins"] = capo_apigatewayv2.types.cors_origin_list._serialize_json(
            value["allow_origins"]
        )
    if "expose_headers" in value:
        import capo_apigatewayv2.types.cors_header_list

        out["exposeHeaders"] = capo_apigatewayv2.types.cors_header_list._serialize_json(
            value["expose_headers"]
        )
    if "max_age" in value:
        out["maxAge"] = value["max_age"]
    return out


def _deserialize_json(data: dict) -> Cors:
    out: Cors = {}  # type: ignore[typeddict-item]
    if data.get("allowCredentials") is not None:
        out["allow_credentials"] = data["allowCredentials"]
    if data.get("allowHeaders") is not None:
        import capo_apigatewayv2.types.cors_header_list

        out["allow_headers"] = (
            capo_apigatewayv2.types.cors_header_list._deserialize_json(
                data["allowHeaders"]
            )
        )
    if data.get("allowMethods") is not None:
        import capo_apigatewayv2.types.cors_method_list

        out["allow_methods"] = (
            capo_apigatewayv2.types.cors_method_list._deserialize_json(
                data["allowMethods"]
            )
        )
    if data.get("allowOrigins") is not None:
        import capo_apigatewayv2.types.cors_origin_list

        out["allow_origins"] = (
            capo_apigatewayv2.types.cors_origin_list._deserialize_json(
                data["allowOrigins"]
            )
        )
    if data.get("exposeHeaders") is not None:
        import capo_apigatewayv2.types.cors_header_list

        out["expose_headers"] = (
            capo_apigatewayv2.types.cors_header_list._deserialize_json(
                data["exposeHeaders"]
            )
        )
    if data.get("maxAge") is not None:
        out["max_age"] = data["maxAge"]
    return out
