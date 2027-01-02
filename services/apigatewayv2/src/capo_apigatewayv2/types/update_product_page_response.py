"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#UpdateProductPageResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apigatewayv2.types.__string_min10_max30_pattern_az09
    import capo_apigatewayv2.types.__string_min20_max2048
    import capo_apigatewayv2.types.__timestamp_iso8601
    import capo_apigatewayv2.types.display_content


class UpdateProductPageResponse(TypedDict, closed=True):
    display_content: NotRequired[
        "capo_apigatewayv2.types.display_content.DisplayContent"
    ]
    """<p>The content of the product page.</p>"""
    last_modified: NotRequired[
        "capo_apigatewayv2.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """<p>The timestamp when the product page was last modified.</p>"""
    product_page_arn: NotRequired[
        "capo_apigatewayv2.types.__string_min20_max2048.__stringMin20Max2048"
    ]
    """<p>The ARN of the product page.</p>"""
    product_page_id: NotRequired[
        "capo_apigatewayv2.types.__string_min10_max30_pattern_az09.__stringMin10Max30PatternAZ09"
    ]
    """<p>The product page identifier.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateProductPageResponse:
    out: UpdateProductPageResponse = {}  # type: ignore[typeddict-item]
    if data.get("displayContent") is not None:
        import capo_apigatewayv2.types.display_content

        out["display_content"] = (
            capo_apigatewayv2.types.display_content._deserialize_json(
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
    if data.get("productPageArn") is not None:
        out["product_page_arn"] = data["productPageArn"]
    if data.get("productPageId") is not None:
        out["product_page_id"] = data["productPageId"]
    return out
