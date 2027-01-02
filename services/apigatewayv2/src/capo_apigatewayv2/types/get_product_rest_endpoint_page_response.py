"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#GetProductRestEndpointPageResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apigatewayv2.types.__string
    import capo_apigatewayv2.types.__string_min10_max30_pattern_az09
    import capo_apigatewayv2.types.__string_min20_max2048
    import capo_apigatewayv2.types.__timestamp_iso8601
    import capo_apigatewayv2.types.endpoint_display_content_response
    import capo_apigatewayv2.types.rest_endpoint_identifier
    import capo_apigatewayv2.types.status
    import capo_apigatewayv2.types.status_exception
    import capo_apigatewayv2.types.try_it_state


class GetProductRestEndpointPageResponse(TypedDict, closed=True):
    display_content: NotRequired[
        "capo_apigatewayv2.types.endpoint_display_content_response.EndpointDisplayContentResponse"
    ]
    """<p>The content of the product REST endpoint page.</p>"""
    last_modified: NotRequired[
        "capo_apigatewayv2.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """<p>The timestamp when the product REST endpoint page was last modified.</p>"""
    product_rest_endpoint_page_arn: NotRequired[
        "capo_apigatewayv2.types.__string_min20_max2048.__stringMin20Max2048"
    ]
    """<p>The ARN of the product REST endpoint page.</p>"""
    product_rest_endpoint_page_id: NotRequired[
        "capo_apigatewayv2.types.__string_min10_max30_pattern_az09.__stringMin10Max30PatternAZ09"
    ]
    """<p>The product REST endpoint page identifier.</p>"""
    raw_display_content: NotRequired["capo_apigatewayv2.types.__string.__string"]
    """<p>The raw display content of the product REST endpoint page.</p>"""
    rest_endpoint_identifier: NotRequired[
        "capo_apigatewayv2.types.rest_endpoint_identifier.RestEndpointIdentifier"
    ]
    """<p>The REST endpoint identifier.</p>"""
    status: NotRequired["capo_apigatewayv2.types.status.Status"]
    """<p>The status of the product REST endpoint page.</p>"""
    status_exception: NotRequired[
        "capo_apigatewayv2.types.status_exception.StatusException"
    ]
    """<p>The status exception information.</p>"""
    try_it_state: NotRequired["capo_apigatewayv2.types.try_it_state.TryItState"]
    """<p>The try it state.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetProductRestEndpointPageResponse:
    out: GetProductRestEndpointPageResponse = {}  # type: ignore[typeddict-item]
    if data.get("displayContent") is not None:
        import capo_apigatewayv2.types.endpoint_display_content_response

        out["display_content"] = (
            capo_apigatewayv2.types.endpoint_display_content_response._deserialize_json(
                data["displayContent"]
            )
        )
    if data.get("lastModified") is not None:
        import capo_apigatewayv2.types.__timestamp_iso8601

        out["last_modified"] = (
            capo_apigatewayv2.types.__timestamp_iso8601._deserialize_json(
                data["lastModified"]
            )
        )
    if data.get("productRestEndpointPageArn") is not None:
        out["product_rest_endpoint_page_arn"] = data["productRestEndpointPageArn"]
    if data.get("productRestEndpointPageId") is not None:
        out["product_rest_endpoint_page_id"] = data["productRestEndpointPageId"]
    if data.get("rawDisplayContent") is not None:
        out["raw_display_content"] = data["rawDisplayContent"]
    if data.get("restEndpointIdentifier") is not None:
        import capo_apigatewayv2.types.rest_endpoint_identifier

        out["rest_endpoint_identifier"] = (
            capo_apigatewayv2.types.rest_endpoint_identifier._deserialize_json(
                data["restEndpointIdentifier"]
            )
        )
    if data.get("status") is not None:
        import capo_apigatewayv2.types.status

        out["status"] = capo_apigatewayv2.types.status._deserialize_json(data["status"])
    if data.get("statusException") is not None:
        import capo_apigatewayv2.types.status_exception

        out["status_exception"] = (
            capo_apigatewayv2.types.status_exception._deserialize_json(
                data["statusException"]
            )
        )
    if data.get("tryItState") is not None:
        import capo_apigatewayv2.types.try_it_state

        out["try_it_state"] = capo_apigatewayv2.types.try_it_state._deserialize_json(
            data["tryItState"]
        )
    return out
