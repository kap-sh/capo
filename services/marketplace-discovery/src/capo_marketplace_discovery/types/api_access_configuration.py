"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ApiAccessConfiguration``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_marketplace_discovery.errors import DeserializationError
from capo_marketplace_discovery.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.api_agentic_commerce_configuration
    import capo_marketplace_discovery.types.api_registration_with_seller_configuration


class ApiAccessConfigurationRegistrationWithSellerMember(TypedDict, closed=True):
    registrationWithSeller: "capo_marketplace_discovery.types.api_registration_with_seller_configuration.ApiRegistrationWithSellerConfiguration"


class ApiAccessConfigurationAgenticCommerceMember(TypedDict, closed=True):
    agenticCommerce: "capo_marketplace_discovery.types.api_agentic_commerce_configuration.ApiAgenticCommerceConfiguration"


ApiAccessConfiguration: TypeAlias = (
    ApiAccessConfigurationRegistrationWithSellerMember
    | ApiAccessConfigurationAgenticCommerceMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ApiAccessConfiguration:
    if data.get("registrationWithSeller") is not None:
        import capo_marketplace_discovery.types.api_registration_with_seller_configuration

        return {
            "registrationWithSeller": capo_marketplace_discovery.types.api_registration_with_seller_configuration._deserialize_json(
                data["registrationWithSeller"]
            )
        }
    elif data.get("agenticCommerce") is not None:
        import capo_marketplace_discovery.types.api_agentic_commerce_configuration

        return {
            "agenticCommerce": capo_marketplace_discovery.types.api_agentic_commerce_configuration._deserialize_json(
                data["agenticCommerce"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ApiAccessConfiguration: no recognized variant key")
