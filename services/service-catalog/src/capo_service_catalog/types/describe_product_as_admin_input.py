"""Generated from Smithy shape ``com.amazonaws.servicecatalog#DescribeProductAsAdminInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_catalog.types.accept_language
    import capo_service_catalog.types.id
    import capo_service_catalog.types.product_view_name


class DescribeProductAsAdminInput(TypedDict, closed=True):
    accept_language: NotRequired[
        "capo_service_catalog.types.accept_language.AcceptLanguage"
    ]
    """<p>The language code.</p> <ul> <li> <p> <code>jp</code> - Japanese</p> </li> <li> <p> <code>zh</code> - Chinese</p> </li> </ul>"""
    id: NotRequired["capo_service_catalog.types.id.Id"]
    """<p>The product identifier.</p>"""
    name: NotRequired["capo_service_catalog.types.product_view_name.ProductViewName"]
    """<p>The product name.</p>"""
    source_portfolio_id: NotRequired["capo_service_catalog.types.id.Id"]
    """<p>The unique identifier of the shared portfolio that the specified product is associated with.</p> <p>You can provide this parameter to retrieve the shared TagOptions associated with the product. If this parameter is provided and if TagOptions sharing is enabled in the portfolio share, the API returns both local and shared TagOptions associated with the product. Otherwise only local TagOptions will be returned. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeProductAsAdminInput) -> dict:
    out: dict = {}
    if "accept_language" in value:
        out["AcceptLanguage"] = value["accept_language"]
    if "id" in value:
        out["Id"] = value["id"]
    if "name" in value:
        out["Name"] = value["name"]
    if "source_portfolio_id" in value:
        out["SourcePortfolioId"] = value["source_portfolio_id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DescribeProductAsAdminInput) -> dict:
    out: dict = {}
    if "accept_language" in value:
        out["AcceptLanguage"] = value["accept_language"]
    if "id" in value:
        out["Id"] = value["id"]
    if "name" in value:
        out["Name"] = value["name"]
    if "source_portfolio_id" in value:
        out["SourcePortfolioId"] = value["source_portfolio_id"]
    return out
