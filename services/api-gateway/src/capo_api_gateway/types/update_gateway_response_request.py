"""Generated from Smithy shape ``com.amazonaws.apigateway#UpdateGatewayResponseRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_api_gateway.types.gateway_response_type
    import capo_api_gateway.types.list_of_patch_operation
    import capo_api_gateway.types.string


class UpdateGatewayResponseRequest(TypedDict, closed=True):
    rest_api_id: "capo_api_gateway.types.string.String"
    """<p>The string identifier of the associated RestApi.</p>"""
    response_type: "capo_api_gateway.types.gateway_response_type.GatewayResponseType"
    """<p>The response type of the associated GatewayResponse.</p>"""
    patch_operations: NotRequired[
        "capo_api_gateway.types.list_of_patch_operation.ListOfPatchOperation"
    ]
    """<p>For more information about supported patch operations, see <a href="https://docs.aws.amazon.com/apigateway/latest/api/patch-operations.html">Patch Operations</a>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateGatewayResponseRequest) -> dict:
    out: dict = {}
    if "patch_operations" in value:
        import capo_api_gateway.types.list_of_patch_operation

        out["patchOperations"] = (
            capo_api_gateway.types.list_of_patch_operation.serialize_json(
                value["patch_operations"]
            )
        )
    return out


def deserialize_json(data: dict) -> UpdateGatewayResponseRequest:
    out: UpdateGatewayResponseRequest = {}  # type: ignore[typeddict-item]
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
    if data.get("patchOperations") is not None:
        import capo_api_gateway.types.list_of_patch_operation

        out["patch_operations"] = (
            capo_api_gateway.types.list_of_patch_operation.deserialize_json(
                data["patchOperations"]
            )
        )
    return out
