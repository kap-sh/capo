"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#IntegrationConfig``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_connectcampaignsv2.errors import SerializationError
from capo_connectcampaignsv2.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.customer_profiles_integration_config
    import capo_connectcampaignsv2.types.lambda_integration_config
    import capo_connectcampaignsv2.types.q_connect_integration_config


class IntegrationConfigCustomerProfilesMember(TypedDict, closed=True):
    customerProfiles: "capo_connectcampaignsv2.types.customer_profiles_integration_config.CustomerProfilesIntegrationConfig"


class IntegrationConfigQConnectMember(TypedDict, closed=True):
    qConnect: "capo_connectcampaignsv2.types.q_connect_integration_config.QConnectIntegrationConfig"


IntegrationConfigLambdaMember = TypedDict(
    "IntegrationConfigLambdaMember",
    {
        "lambda": "capo_connectcampaignsv2.types.lambda_integration_config.LambdaIntegrationConfig",
    },
    closed=True,
)

IntegrationConfig: TypeAlias = (
    IntegrationConfigCustomerProfilesMember
    | IntegrationConfigQConnectMember
    | IntegrationConfigLambdaMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: IntegrationConfig) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"IntegrationConfig: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "customerProfiles" in value:
        import capo_connectcampaignsv2.types.customer_profiles_integration_config

        return {
            "customerProfiles": capo_connectcampaignsv2.types.customer_profiles_integration_config._serialize_json(
                value["customerProfiles"]
            )
        }
    elif "qConnect" in value:
        import capo_connectcampaignsv2.types.q_connect_integration_config

        return {
            "qConnect": capo_connectcampaignsv2.types.q_connect_integration_config._serialize_json(
                value["qConnect"]
            )
        }
    elif "lambda" in value:
        import capo_connectcampaignsv2.types.lambda_integration_config

        return {
            "lambda": capo_connectcampaignsv2.types.lambda_integration_config._serialize_json(
                value["lambda"]
            )
        }
    else:
        raise SerializationError("IntegrationConfig: no variant present")
