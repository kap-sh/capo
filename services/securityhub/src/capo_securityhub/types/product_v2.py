"""Generated from Smithy shape ``com.amazonaws.securityhub#ProductV2``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.category_list
    import capo_securityhub.types.integration_v2_type_list
    import capo_securityhub.types.non_empty_string


class ProductV2(TypedDict, closed=True):
    product_v2_name: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The name of the productV2.</p>"""
    company_name: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The name of the organization or vendor that provides the productV2.</p>"""
    description: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>Detailed information about the productV2.</p>"""
    categories: NotRequired["capo_securityhub.types.category_list.CategoryList"]
    """<p>The domains or functional areas the productV2 addresses.</p>"""
    integration_v2_types: NotRequired[
        "capo_securityhub.types.integration_v2_type_list.IntegrationV2TypeList"
    ]
    """<p>The type of integration.</p>"""
    marketplace_url: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The console URL where you can purchase or subscribe to products.</p>"""
    activation_url: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The URL to the serviceV@ or productV2 documentation about the integration, which includes how to activate the integration.</p>"""
    marketplace_product_id: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The identifier for the Amazon Web Services Marketplace product associated with this integration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ProductV2:
    out: ProductV2 = {}  # type: ignore[typeddict-item]
    if data.get("ProductV2Name") is not None:
        out["product_v2_name"] = data["ProductV2Name"]
    if data.get("CompanyName") is not None:
        out["company_name"] = data["CompanyName"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Categories") is not None:
        import capo_securityhub.types.category_list

        out["categories"] = capo_securityhub.types.category_list._deserialize_json(
            data["Categories"]
        )
    if data.get("IntegrationV2Types") is not None:
        import capo_securityhub.types.integration_v2_type_list

        out["integration_v2_types"] = (
            capo_securityhub.types.integration_v2_type_list._deserialize_json(
                data["IntegrationV2Types"]
            )
        )
    if data.get("MarketplaceUrl") is not None:
        out["marketplace_url"] = data["MarketplaceUrl"]
    if data.get("ActivationUrl") is not None:
        out["activation_url"] = data["ActivationUrl"]
    if data.get("MarketplaceProductId") is not None:
        out["marketplace_product_id"] = data["MarketplaceProductId"]
    return out
