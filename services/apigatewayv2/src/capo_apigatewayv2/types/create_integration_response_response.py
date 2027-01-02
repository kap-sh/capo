"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#CreateIntegrationResponseResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apigatewayv2.types.content_handling_strategy
    import capo_apigatewayv2.types.id
    import capo_apigatewayv2.types.integration_parameters
    import capo_apigatewayv2.types.selection_expression
    import capo_apigatewayv2.types.selection_key
    import capo_apigatewayv2.types.template_map


class CreateIntegrationResponseResponse(TypedDict, closed=True):
    content_handling_strategy: NotRequired[
        "capo_apigatewayv2.types.content_handling_strategy.ContentHandlingStrategy"
    ]
    """<p>Supported only for WebSocket APIs. Specifies how to handle response payload content type conversions. Supported values are CONVERT_TO_BINARY and CONVERT_TO_TEXT, with the following behaviors:</p> <p>CONVERT_TO_BINARY: Converts a response payload from a Base64-encoded string to the corresponding binary blob.</p> <p>CONVERT_TO_TEXT: Converts a response payload from a binary blob to a Base64-encoded string.</p> <p>If this property is not defined, the response payload will be passed through from the integration response to the route response or method response without modification.</p>"""
    integration_response_id: NotRequired["capo_apigatewayv2.types.id.Id"]
    """<p>The integration response ID.</p>"""
    integration_response_key: NotRequired[
        "capo_apigatewayv2.types.selection_key.SelectionKey"
    ]
    """<p>The integration response key.</p>"""
    response_parameters: NotRequired[
        "capo_apigatewayv2.types.integration_parameters.IntegrationParameters"
    ]
    """<p>A key-value map specifying response parameters that are passed to the method response from the backend. The key is a method response header parameter name and the mapped value is an integration response header value, a static value enclosed within a pair of single quotes, or a JSON expression from the integration response body. The mapping key must match the pattern of method.response.header.{name}, where name is a valid and unique header name. The mapped non-static value must match the pattern of integration.response.header.{name} or integration.response.body.{JSON-expression}, where name is a valid and unique response header name and JSON-expression is a valid JSON expression without the $ prefix.</p>"""
    response_templates: NotRequired["capo_apigatewayv2.types.template_map.TemplateMap"]
    """<p>The collection of response templates for the integration response as a string-to-string map of key-value pairs. Response templates are represented as a key/value map, with a content-type as the key and a template as the value.</p>"""
    template_selection_expression: NotRequired[
        "capo_apigatewayv2.types.selection_expression.SelectionExpression"
    ]
    """<p>The template selection expressions for the integration response.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateIntegrationResponseResponse:
    out: CreateIntegrationResponseResponse = {}  # type: ignore[typeddict-item]
    if data.get("contentHandlingStrategy") is not None:
        import capo_apigatewayv2.types.content_handling_strategy

        out["content_handling_strategy"] = (
            capo_apigatewayv2.types.content_handling_strategy._deserialize_json(
                data["contentHandlingStrategy"]
            )
        )
    if data.get("integrationResponseId") is not None:
        out["integration_response_id"] = data["integrationResponseId"]
    if data.get("integrationResponseKey") is not None:
        out["integration_response_key"] = data["integrationResponseKey"]
    if data.get("responseParameters") is not None:
        import capo_apigatewayv2.types.integration_parameters

        out["response_parameters"] = (
            capo_apigatewayv2.types.integration_parameters._deserialize_json(
                data["responseParameters"]
            )
        )
    if data.get("responseTemplates") is not None:
        import capo_apigatewayv2.types.template_map

        out["response_templates"] = (
            capo_apigatewayv2.types.template_map._deserialize_json(
                data["responseTemplates"]
            )
        )
    if data.get("templateSelectionExpression") is not None:
        out["template_selection_expression"] = data["templateSelectionExpression"]
    return out
