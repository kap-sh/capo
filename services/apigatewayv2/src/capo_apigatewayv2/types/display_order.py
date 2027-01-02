"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#DisplayOrder``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apigatewayv2.types.__list_of__string_min20_max2048
    import capo_apigatewayv2.types.__list_of_section
    import capo_apigatewayv2.types.__string_min20_max2048


class DisplayOrder(TypedDict, closed=True):
    contents: NotRequired["capo_apigatewayv2.types.__list_of_section.__listOfSection"]
    """<p>Represents a list of sections which include section name and list of product REST endpoints for a product.</p>"""
    overview_page_arn: NotRequired[
        "capo_apigatewayv2.types.__string_min20_max2048.__stringMin20Max2048"
    ]
    """<p>The ARN of the overview page.</p>"""
    product_page_arns: NotRequired[
        "capo_apigatewayv2.types.__list_of__string_min20_max2048.__listOf__stringMin20Max2048"
    ]
    """<p>The product page ARNs.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DisplayOrder) -> dict:
    out: dict = {}
    if "contents" in value:
        import capo_apigatewayv2.types.__list_of_section

        out["contents"] = capo_apigatewayv2.types.__list_of_section._serialize_json(
            value["contents"]
        )
    if "overview_page_arn" in value:
        out["overviewPageArn"] = value["overview_page_arn"]
    if "product_page_arns" in value:
        import capo_apigatewayv2.types.__list_of__string_min20_max2048

        out["productPageArns"] = (
            capo_apigatewayv2.types.__list_of__string_min20_max2048._serialize_json(
                value["product_page_arns"]
            )
        )
    return out


def _deserialize_json(data: dict) -> DisplayOrder:
    out: DisplayOrder = {}  # type: ignore[typeddict-item]
    if data.get("contents") is not None:
        import capo_apigatewayv2.types.__list_of_section

        out["contents"] = capo_apigatewayv2.types.__list_of_section._deserialize_json(
            data["contents"]
        )
    if data.get("overviewPageArn") is not None:
        out["overview_page_arn"] = data["overviewPageArn"]
    if data.get("productPageArns") is not None:
        import capo_apigatewayv2.types.__list_of__string_min20_max2048

        out["product_page_arns"] = (
            capo_apigatewayv2.types.__list_of__string_min20_max2048._deserialize_json(
                data["productPageArns"]
            )
        )
    return out
