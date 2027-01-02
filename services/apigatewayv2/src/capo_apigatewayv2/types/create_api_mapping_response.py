"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#CreateApiMappingResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apigatewayv2.types.id
    import capo_apigatewayv2.types.selection_key
    import capo_apigatewayv2.types.string_with_length_between1_and128


class CreateApiMappingResponse(TypedDict, closed=True):
    api_id: NotRequired["capo_apigatewayv2.types.id.Id"]
    """<p>The API identifier.</p>"""
    api_mapping_id: NotRequired["capo_apigatewayv2.types.id.Id"]
    """<p>The API mapping identifier.</p>"""
    api_mapping_key: NotRequired["capo_apigatewayv2.types.selection_key.SelectionKey"]
    """<p>The API mapping key.</p>"""
    stage: NotRequired[
        "capo_apigatewayv2.types.string_with_length_between1_and128.StringWithLengthBetween1And128"
    ]
    """<p>The API stage.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateApiMappingResponse:
    out: CreateApiMappingResponse = {}  # type: ignore[typeddict-item]
    if data.get("apiId") is not None:
        out["api_id"] = data["apiId"]
    if data.get("apiMappingId") is not None:
        out["api_mapping_id"] = data["apiMappingId"]
    if data.get("apiMappingKey") is not None:
        out["api_mapping_key"] = data["apiMappingKey"]
    if data.get("stage") is not None:
        out["stage"] = data["stage"]
    return out
