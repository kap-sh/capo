"""Generated from Smithy shape ``com.amazonaws.apigateway#TestInvokeMethodResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_api_gateway.types.integer
    import capo_api_gateway.types.long
    import capo_api_gateway.types.map_of_string_to_list
    import capo_api_gateway.types.map_of_string_to_string
    import capo_api_gateway.types.string


class TestInvokeMethodResponse(TypedDict, closed=True):
    status: "capo_api_gateway.types.integer.Integer"
    """<p>The HTTP status code.</p>"""
    body: NotRequired["capo_api_gateway.types.string.String"]
    """<p>The body of the HTTP response.</p>"""
    headers: NotRequired[
        "capo_api_gateway.types.map_of_string_to_string.MapOfStringToString"
    ]
    """<p>The headers of the HTTP response.</p>"""
    multi_value_headers: NotRequired[
        "capo_api_gateway.types.map_of_string_to_list.MapOfStringToList"
    ]
    """<p>The headers of the HTTP response as a map from string to list of values.</p>"""
    log: NotRequired["capo_api_gateway.types.string.String"]
    """<p>The API Gateway execution log for the test invoke request.</p>"""
    latency: "capo_api_gateway.types.long.Long"
    """<p>The execution latency, in ms, of the test invoke request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TestInvokeMethodResponse:
    out: TestInvokeMethodResponse = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        out["status"] = data["status"]
    else:
        out["status"] = 0
    if data.get("body") is not None:
        out["body"] = data["body"]
    if data.get("headers") is not None:
        import capo_api_gateway.types.map_of_string_to_string

        out["headers"] = (
            capo_api_gateway.types.map_of_string_to_string._deserialize_json(
                data["headers"]
            )
        )
    if data.get("multiValueHeaders") is not None:
        import capo_api_gateway.types.map_of_string_to_list

        out["multi_value_headers"] = (
            capo_api_gateway.types.map_of_string_to_list._deserialize_json(
                data["multiValueHeaders"]
            )
        )
    if data.get("log") is not None:
        out["log"] = data["log"]
    if data.get("latency") is not None:
        out["latency"] = data["latency"]
    else:
        out["latency"] = 0
    return out
