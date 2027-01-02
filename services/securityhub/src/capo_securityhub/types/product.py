"""Generated from Smithy shape ``com.amazonaws.securityhub#Product``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.category_list
    import capo_securityhub.types.integration_type_list
    import capo_securityhub.types.non_empty_string


class Product(TypedDict, closed=True):
    product_arn: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The ARN assigned to the product.</p>"""
    product_name: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The name of the product.</p>"""
    company_name: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The name of the company that provides the product.</p>"""
    description: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>A description of the product.</p>"""
    categories: NotRequired["capo_securityhub.types.category_list.CategoryList"]
    """<p>The categories assigned to the product.</p>"""
    integration_types: NotRequired[
        "capo_securityhub.types.integration_type_list.IntegrationTypeList"
    ]
    """<p>The types of integration that the product supports. Available values are the following.</p> <ul> <li> <p> <code>SEND_FINDINGS_TO_SECURITY_HUB</code> - The integration sends findings to Security Hub CSPM.</p> </li> <li> <p> <code>RECEIVE_FINDINGS_FROM_SECURITY_HUB</code> - The integration receives findings from Security Hub CSPM.</p> </li> <li> <p> <code>UPDATE_FINDINGS_IN_SECURITY_HUB</code> - The integration does not send new findings to Security Hub CSPM, but does make updates to the findings that it receives from Security Hub CSPM.</p> </li> </ul>"""
    marketplace_url: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>For integrations with Amazon Web Services services, the Amazon Web Services Console URL from which to activate the service.</p> <p>For integrations with third-party products, the Amazon Web Services Marketplace URL from which to subscribe to or purchase the product.</p>"""
    activation_url: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The URL to the service or product documentation about the integration with Security Hub CSPM, including how to activate the integration.</p>"""
    product_subscription_resource_policy: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The resource policy associated with the product.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Product:
    out: Product = {}  # type: ignore[typeddict-item]
    if data.get("ProductArn") is not None:
        out["product_arn"] = data["ProductArn"]
    if data.get("ProductName") is not None:
        out["product_name"] = data["ProductName"]
    if data.get("CompanyName") is not None:
        out["company_name"] = data["CompanyName"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Categories") is not None:
        import capo_securityhub.types.category_list

        out["categories"] = capo_securityhub.types.category_list._deserialize_json(
            data["Categories"]
        )
    if data.get("IntegrationTypes") is not None:
        import capo_securityhub.types.integration_type_list

        out["integration_types"] = (
            capo_securityhub.types.integration_type_list._deserialize_json(
                data["IntegrationTypes"]
            )
        )
    if data.get("MarketplaceUrl") is not None:
        out["marketplace_url"] = data["MarketplaceUrl"]
    if data.get("ActivationUrl") is not None:
        out["activation_url"] = data["ActivationUrl"]
    if data.get("ProductSubscriptionResourcePolicy") is not None:
        out["product_subscription_resource_policy"] = data[
            "ProductSubscriptionResourcePolicy"
        ]
    return out
