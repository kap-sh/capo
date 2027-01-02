"""Generated from Smithy shape ``com.amazonaws.lambda#Cors``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.allow_credentials
    import capo_lambda.types.allow_methods_list
    import capo_lambda.types.allow_origins_list
    import capo_lambda.types.headers_list
    import capo_lambda.types.max_age


class Cors(TypedDict, closed=True):
    allow_credentials: NotRequired[
        "capo_lambda.types.allow_credentials.AllowCredentials"
    ]
    """<p>Whether to allow cookies or other credentials in requests to your function URL. The default is <code>false</code>.</p>"""
    allow_headers: NotRequired["capo_lambda.types.headers_list.HeadersList"]
    """<p>The HTTP headers that origins can include in requests to your function URL. For example: <code>Date</code>, <code>Keep-Alive</code>, <code>X-Custom-Header</code>.</p>"""
    allow_methods: NotRequired["capo_lambda.types.allow_methods_list.AllowMethodsList"]
    """<p>The HTTP methods that are allowed when calling your function URL. For example: <code>GET</code>, <code>POST</code>, <code>DELETE</code>, or the wildcard character (<code>*</code>).</p>"""
    allow_origins: NotRequired["capo_lambda.types.allow_origins_list.AllowOriginsList"]
    """<p>The origins that can access your function URL. You can list any number of specific origins, separated by a comma. For example: <code>https://www.example.com</code>, <code>http://localhost:60905</code>.</p> <p>Alternatively, you can grant access to all origins using the wildcard character (<code>*</code>).</p>"""
    expose_headers: NotRequired["capo_lambda.types.headers_list.HeadersList"]
    """<p>The HTTP headers in your function response that you want to expose to origins that call your function URL. For example: <code>Date</code>, <code>Keep-Alive</code>, <code>X-Custom-Header</code>.</p>"""
    max_age: NotRequired["capo_lambda.types.max_age.MaxAge"]
    """<p>The maximum amount of time, in seconds, that web browsers can cache results of a preflight request. By default, this is set to <code>0</code>, which means that the browser doesn't cache results.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Cors) -> dict:
    out: dict = {}
    if "allow_credentials" in value:
        out["AllowCredentials"] = value["allow_credentials"]
    if "allow_headers" in value:
        import capo_lambda.types.headers_list

        out["AllowHeaders"] = capo_lambda.types.headers_list._serialize_json(
            value["allow_headers"]
        )
    if "allow_methods" in value:
        import capo_lambda.types.allow_methods_list

        out["AllowMethods"] = capo_lambda.types.allow_methods_list._serialize_json(
            value["allow_methods"]
        )
    if "allow_origins" in value:
        import capo_lambda.types.allow_origins_list

        out["AllowOrigins"] = capo_lambda.types.allow_origins_list._serialize_json(
            value["allow_origins"]
        )
    if "expose_headers" in value:
        import capo_lambda.types.headers_list

        out["ExposeHeaders"] = capo_lambda.types.headers_list._serialize_json(
            value["expose_headers"]
        )
    if "max_age" in value:
        out["MaxAge"] = value["max_age"]
    return out


def _deserialize_json(data: dict) -> Cors:
    out: Cors = {}  # type: ignore[typeddict-item]
    if data.get("AllowCredentials") is not None:
        out["allow_credentials"] = data["AllowCredentials"]
    if data.get("AllowHeaders") is not None:
        import capo_lambda.types.headers_list

        out["allow_headers"] = capo_lambda.types.headers_list._deserialize_json(
            data["AllowHeaders"]
        )
    if data.get("AllowMethods") is not None:
        import capo_lambda.types.allow_methods_list

        out["allow_methods"] = capo_lambda.types.allow_methods_list._deserialize_json(
            data["AllowMethods"]
        )
    if data.get("AllowOrigins") is not None:
        import capo_lambda.types.allow_origins_list

        out["allow_origins"] = capo_lambda.types.allow_origins_list._deserialize_json(
            data["AllowOrigins"]
        )
    if data.get("ExposeHeaders") is not None:
        import capo_lambda.types.headers_list

        out["expose_headers"] = capo_lambda.types.headers_list._deserialize_json(
            data["ExposeHeaders"]
        )
    if data.get("MaxAge") is not None:
        out["max_age"] = data["MaxAge"]
    return out
