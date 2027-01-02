"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#UpdateApiMappingRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apigatewayv2.types.__string
    import capo_apigatewayv2.types.id
    import capo_apigatewayv2.types.selection_key
    import capo_apigatewayv2.types.string_with_length_between1_and128


class UpdateApiMappingRequest(TypedDict, closed=True):
    api_id: NotRequired["capo_apigatewayv2.types.id.Id"]
    """<p>The API identifier.</p>"""
    api_mapping_id: "capo_apigatewayv2.types.__string.__string"
    """<p>The API mapping identifier.</p>"""
    api_mapping_key: NotRequired["capo_apigatewayv2.types.selection_key.SelectionKey"]
    """<p>The API mapping key.</p>"""
    domain_name: "capo_apigatewayv2.types.__string.__string"
    """<p>The domain name.</p>"""
    stage: NotRequired[
        "capo_apigatewayv2.types.string_with_length_between1_and128.StringWithLengthBetween1And128"
    ]
    """<p>The API stage.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateApiMappingRequest) -> dict:
    out: dict = {}
    if "api_id" in value:
        out["apiId"] = value["api_id"]
    if "api_mapping_key" in value:
        out["apiMappingKey"] = value["api_mapping_key"]
    if "stage" in value:
        out["stage"] = value["stage"]
    return out
