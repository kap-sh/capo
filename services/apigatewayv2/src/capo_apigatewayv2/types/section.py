"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#Section``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apigatewayv2.types.__list_of__string_min20_max2048
    import capo_apigatewayv2.types.__string


class Section(TypedDict, closed=True):
    product_rest_endpoint_page_arns: NotRequired[
        "capo_apigatewayv2.types.__list_of__string_min20_max2048.__listOf__stringMin20Max2048"
    ]
    """<p>The ARNs of the product REST endpoint pages in a portal product.</p>"""
    section_name: NotRequired["capo_apigatewayv2.types.__string.__string"]
    """<p>The section name.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Section) -> dict:
    out: dict = {}
    if "product_rest_endpoint_page_arns" in value:
        import capo_apigatewayv2.types.__list_of__string_min20_max2048

        out["productRestEndpointPageArns"] = (
            capo_apigatewayv2.types.__list_of__string_min20_max2048._serialize_json(
                value["product_rest_endpoint_page_arns"]
            )
        )
    if "section_name" in value:
        out["sectionName"] = value["section_name"]
    return out


def _deserialize_json(data: dict) -> Section:
    out: Section = {}  # type: ignore[typeddict-item]
    if data.get("productRestEndpointPageArns") is not None:
        import capo_apigatewayv2.types.__list_of__string_min20_max2048

        out["product_rest_endpoint_page_arns"] = (
            capo_apigatewayv2.types.__list_of__string_min20_max2048._deserialize_json(
                data["productRestEndpointPageArns"]
            )
        )
    if data.get("sectionName") is not None:
        out["section_name"] = data["sectionName"]
    return out
