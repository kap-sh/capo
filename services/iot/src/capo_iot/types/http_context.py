"""Generated from Smithy shape ``com.amazonaws.iot#HttpContext``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.http_headers
    import capo_iot.types.http_query_string


class HttpContext(TypedDict, closed=True):
    headers: NotRequired["capo_iot.types.http_headers.HttpHeaders"]
    """<p>The header keys and values in an HTTP authorization request.</p>"""
    query_string: NotRequired["capo_iot.types.http_query_string.HttpQueryString"]
    """<p>The query string keys and values in an HTTP authorization request.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: HttpContext) -> dict:
    out: dict = {}
    if "headers" in value:
        import capo_iot.types.http_headers

        out["headers"] = capo_iot.types.http_headers._serialize_json(value["headers"])
    if "query_string" in value:
        out["queryString"] = value["query_string"]
    return out
