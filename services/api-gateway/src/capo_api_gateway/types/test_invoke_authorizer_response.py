"""Generated from Smithy shape ``com.amazonaws.apigateway#TestInvokeAuthorizerResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_api_gateway.types.integer
    import capo_api_gateway.types.long
    import capo_api_gateway.types.map_of_string_to_list
    import capo_api_gateway.types.map_of_string_to_string
    import capo_api_gateway.types.string


class TestInvokeAuthorizerResponse(TypedDict, closed=True):
    client_status: "capo_api_gateway.types.integer.Integer"
    """<p>The HTTP status code that the client would have received. Value is 0 if the authorizer succeeded.</p>"""
    log: NotRequired["capo_api_gateway.types.string.String"]
    """<p>The API Gateway execution log for the test authorizer request.</p>"""
    latency: "capo_api_gateway.types.long.Long"
    """<p>The execution latency, in ms, of the test authorizer request.</p>"""
    principal_id: NotRequired["capo_api_gateway.types.string.String"]
    """<p>The principal identity returned by the Authorizer</p>"""
    policy: NotRequired["capo_api_gateway.types.string.String"]
    """<p>The JSON policy document returned by the Authorizer</p>"""
    authorization: NotRequired[
        "capo_api_gateway.types.map_of_string_to_list.MapOfStringToList"
    ]
    """<p>The authorization response.</p>"""
    claims: NotRequired[
        "capo_api_gateway.types.map_of_string_to_string.MapOfStringToString"
    ]
    """<p>The open identity claims, with any supported custom attributes, returned from the Cognito Your User Pool configured for the API.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TestInvokeAuthorizerResponse:
    out: TestInvokeAuthorizerResponse = {}  # type: ignore[typeddict-item]
    if data.get("clientStatus") is not None:
        out["client_status"] = data["clientStatus"]
    else:
        out["client_status"] = 0
    if data.get("log") is not None:
        out["log"] = data["log"]
    if data.get("latency") is not None:
        out["latency"] = data["latency"]
    else:
        out["latency"] = 0
    if data.get("principalId") is not None:
        out["principal_id"] = data["principalId"]
    if data.get("policy") is not None:
        out["policy"] = data["policy"]
    if data.get("authorization") is not None:
        import capo_api_gateway.types.map_of_string_to_list

        out["authorization"] = (
            capo_api_gateway.types.map_of_string_to_list._deserialize_json(
                data["authorization"]
            )
        )
    if data.get("claims") is not None:
        import capo_api_gateway.types.map_of_string_to_string

        out["claims"] = (
            capo_api_gateway.types.map_of_string_to_string._deserialize_json(
                data["claims"]
            )
        )
    return out
