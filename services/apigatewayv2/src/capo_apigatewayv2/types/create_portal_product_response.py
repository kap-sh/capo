"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#CreatePortalProductResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apigatewayv2.types.__string_min0_max1024
    import capo_apigatewayv2.types.__string_min1_max255
    import capo_apigatewayv2.types.__string_min10_max30_pattern_az09
    import capo_apigatewayv2.types.__string_min20_max2048
    import capo_apigatewayv2.types.__timestamp_iso8601
    import capo_apigatewayv2.types.display_order
    import capo_apigatewayv2.types.tags


class CreatePortalProductResponse(TypedDict, closed=True):
    description: NotRequired[
        "capo_apigatewayv2.types.__string_min0_max1024.__stringMin0Max1024"
    ]
    """<p>A description of the portal product.</p>"""
    display_name: NotRequired[
        "capo_apigatewayv2.types.__string_min1_max255.__stringMin1Max255"
    ]
    """<p>The display name for the portal product.</p>"""
    display_order: NotRequired["capo_apigatewayv2.types.display_order.DisplayOrder"]
    """<p>The visual ordering of the product pages and product REST endpoint pages in a published portal.</p>"""
    last_modified: NotRequired[
        "capo_apigatewayv2.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """<p>The timestamp when the portal product was last modified.</p>"""
    portal_product_arn: NotRequired[
        "capo_apigatewayv2.types.__string_min20_max2048.__stringMin20Max2048"
    ]
    """<p>The ARN of the portal product.</p>"""
    portal_product_id: NotRequired[
        "capo_apigatewayv2.types.__string_min10_max30_pattern_az09.__stringMin10Max30PatternAZ09"
    ]
    """<p>The portal product identifier.</p>"""
    tags: NotRequired["capo_apigatewayv2.types.tags.Tags"]
    """<p>The collection of tags. Each tag element is associated with a given resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreatePortalProductResponse:
    out: CreatePortalProductResponse = {}  # type: ignore[typeddict-item]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    if data.get("displayOrder") is not None:
        import capo_apigatewayv2.types.display_order

        out["display_order"] = capo_apigatewayv2.types.display_order._deserialize_json(
            data["displayOrder"]
        )
    if data.get("lastModified") is not None:
        import capo_apigatewayv2.types.__timestamp_iso8601

        out["last_modified"] = (
            capo_apigatewayv2.types.__timestamp_iso8601._deserialize_json(
                data["lastModified"]
            )
        )
    if data.get("portalProductArn") is not None:
        out["portal_product_arn"] = data["portalProductArn"]
    if data.get("portalProductId") is not None:
        out["portal_product_id"] = data["portalProductId"]
    if data.get("tags") is not None:
        import capo_apigatewayv2.types.tags

        out["tags"] = capo_apigatewayv2.types.tags._deserialize_json(data["tags"])
    return out
