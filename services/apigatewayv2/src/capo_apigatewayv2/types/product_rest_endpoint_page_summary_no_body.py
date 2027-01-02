"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#ProductRestEndpointPageSummaryNoBody``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apigatewayv2.types.__string_min1_max255
    import capo_apigatewayv2.types.__string_min1_max1024
    import capo_apigatewayv2.types.__string_min10_max30_pattern_az09
    import capo_apigatewayv2.types.__string_min20_max2048
    import capo_apigatewayv2.types.__timestamp_iso8601
    import capo_apigatewayv2.types.rest_endpoint_identifier
    import capo_apigatewayv2.types.status
    import capo_apigatewayv2.types.status_exception
    import capo_apigatewayv2.types.try_it_state


class ProductRestEndpointPageSummaryNoBody(TypedDict, closed=True):
    endpoint: NotRequired[
        "capo_apigatewayv2.types.__string_min1_max1024.__stringMin1Max1024"
    ]
    """<p>The endpoint of the product REST endpoint page.</p>"""
    last_modified: NotRequired[
        "capo_apigatewayv2.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """<p>The timestamp when the product REST endpoint page was last modified.</p>"""
    operation_name: NotRequired[
        "capo_apigatewayv2.types.__string_min1_max255.__stringMin1Max255"
    ]
    """<p>The operation name of the product REST endpoint.</p>"""
    product_rest_endpoint_page_arn: NotRequired[
        "capo_apigatewayv2.types.__string_min20_max2048.__stringMin20Max2048"
    ]
    """<p>The ARN of the product REST endpoint page.</p>"""
    product_rest_endpoint_page_id: NotRequired[
        "capo_apigatewayv2.types.__string_min10_max30_pattern_az09.__stringMin10Max30PatternAZ09"
    ]
    """<p>The product REST endpoint page identifier.</p>"""
    rest_endpoint_identifier: NotRequired[
        "capo_apigatewayv2.types.rest_endpoint_identifier.RestEndpointIdentifier"
    ]
    """<p>The REST endpoint identifier.</p>"""
    status: NotRequired["capo_apigatewayv2.types.status.Status"]
    """<p>The status.</p>"""
    status_exception: NotRequired[
        "capo_apigatewayv2.types.status_exception.StatusException"
    ]
    """<p>The status exception information.</p>"""
    try_it_state: NotRequired["capo_apigatewayv2.types.try_it_state.TryItState"]
    """<p>The try it state of a product REST endpoint page.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ProductRestEndpointPageSummaryNoBody:
    out: ProductRestEndpointPageSummaryNoBody = {}  # type: ignore[typeddict-item]
    if data.get("endpoint") is not None:
        out["endpoint"] = data["endpoint"]
    if data.get("lastModified") is not None:
        import capo_apigatewayv2.types.__timestamp_iso8601

        out["last_modified"] = (
            capo_apigatewayv2.types.__timestamp_iso8601._deserialize_json(
                data["lastModified"]
            )
        )
    if data.get("operationName") is not None:
        out["operation_name"] = data["operationName"]
    if data.get("productRestEndpointPageArn") is not None:
        out["product_rest_endpoint_page_arn"] = data["productRestEndpointPageArn"]
    if data.get("productRestEndpointPageId") is not None:
        out["product_rest_endpoint_page_id"] = data["productRestEndpointPageId"]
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
