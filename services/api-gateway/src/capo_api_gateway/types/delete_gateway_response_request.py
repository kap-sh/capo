"""Generated from Smithy shape ``com.amazonaws.apigateway#DeleteGatewayResponseRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_api_gateway.types.gateway_response_type
    import capo_api_gateway.types.string


class DeleteGatewayResponseRequest(TypedDict, closed=True):
    rest_api_id: "capo_api_gateway.types.string.String"
    """<p>The string identifier of the associated RestApi.</p>"""
    response_type: "capo_api_gateway.types.gateway_response_type.GatewayResponseType"
    """<p>The response type of the associated GatewayResponse.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteGatewayResponseRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteGatewayResponseRequest:
    out: DeleteGatewayResponseRequest = {}  # type: ignore[typeddict-item]
    if data.get("restApiId") is not None:
        out["rest_api_id"] = data["restApiId"]
    else:
        out["rest_api_id"] = ""
    if data.get("responseType") is not None:
        import capo_api_gateway.types.gateway_response_type

        out["response_type"] = (
            capo_api_gateway.types.gateway_response_type.deserialize_json(
                data["responseType"]
            )
        )
    else:
        import typing

        out["response_type"] = typing.cast(
            "capo_api_gateway.types.gateway_response_type.GatewayResponseType", ""
        )
    return out
