"""Generated from Smithy shape ``com.amazonaws.marketplacedeployment#DataAsAServiceConfigurationDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_deployment.types.deployment_configuration_fulfillment_url


class DataAsAServiceConfigurationDetail(TypedDict, closed=True):
    fulfillment_url: "capo_marketplace_deployment.types.deployment_configuration_fulfillment_url.DeploymentConfigurationFulfillmentUrl"
    """<p>The HTTPS URL that AWS Marketplace redirects buyers to after they subscribe to the product. The value must be a valid URI that uses the HTTPS scheme. Maximum length: 2,048 characters.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DataAsAServiceConfigurationDetail) -> dict:
    out: dict = {}
    out["fulfillmentUrl"] = value["fulfillment_url"]
    return out


def _deserialize_json(data: dict) -> DataAsAServiceConfigurationDetail:
    out: DataAsAServiceConfigurationDetail = {}  # type: ignore[typeddict-item]
    if data.get("fulfillmentUrl") is not None:
        out["fulfillment_url"] = data["fulfillmentUrl"]
    else:
        out["fulfillment_url"] = ""
    return out
