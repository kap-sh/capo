"""Generated from Smithy shape ``com.amazonaws.apigateway#MethodResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_api_gateway.types.map_of_string_to_boolean
    import capo_api_gateway.types.map_of_string_to_string
    import capo_api_gateway.types.status_code


class MethodResponse(TypedDict, closed=True):
    status_code: NotRequired["capo_api_gateway.types.status_code.StatusCode"]
    """<p>The method response's status code.</p>"""
    response_parameters: NotRequired[
        "capo_api_gateway.types.map_of_string_to_boolean.MapOfStringToBoolean"
    ]
    """<p>A key-value map specifying required or optional response parameters that API Gateway can send back to the caller. A key defines a method response header and the value specifies whether the associated method response header is required or not. The expression of the key must match the pattern <code>method.response.header.{name}</code>, where <code>name</code> is a valid and unique header name. API Gateway passes certain integration response data to the method response headers specified here according to the mapping you prescribe in the API's IntegrationResponse. The integration response data that can be mapped include an integration response header expressed in <code>integration.response.header.{name}</code>, a static value enclosed within a pair of single quotes (e.g., <code>'application/json'</code>), or a JSON expression from the back-end response payload in the form of <code>integration.response.body.{JSON-expression}</code>, where <code>JSON-expression</code> is a valid JSON expression without the <code>$</code> prefix.)</p>"""
    response_models: NotRequired[
        "capo_api_gateway.types.map_of_string_to_string.MapOfStringToString"
    ]
    """<p>Specifies the Model resources used for the response's content-type. Response models are represented as a key/value map, with a content-type as the key and a Model name as the value.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MethodResponse:
    out: MethodResponse = {}  # type: ignore[typeddict-item]
    if data.get("statusCode") is not None:
        out["status_code"] = data["statusCode"]
    if data.get("responseParameters") is not None:
        import capo_api_gateway.types.map_of_string_to_boolean

        out["response_parameters"] = (
            capo_api_gateway.types.map_of_string_to_boolean._deserialize_json(
                data["responseParameters"]
            )
        )
    if data.get("responseModels") is not None:
        import capo_api_gateway.types.map_of_string_to_string

        out["response_models"] = (
            capo_api_gateway.types.map_of_string_to_string._deserialize_json(
                data["responseModels"]
            )
        )
    return out
