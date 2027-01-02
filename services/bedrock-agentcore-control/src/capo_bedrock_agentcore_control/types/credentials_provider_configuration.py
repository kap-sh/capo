"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#CredentialsProviderConfiguration``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore_control.errors import (
    DeserializationError,
    SerializationError,
)
from capo_bedrock_agentcore_control.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.aws_billing_connector_configuration
    import capo_bedrock_agentcore_control.types.payment_credential_provider_configuration


class CredentialsProviderConfigurationCoinbaseCDPMember(TypedDict, closed=True):
    coinbaseCDP: "capo_bedrock_agentcore_control.types.payment_credential_provider_configuration.PaymentCredentialProviderConfiguration"


class CredentialsProviderConfigurationStripePrivyMember(TypedDict, closed=True):
    stripePrivy: "capo_bedrock_agentcore_control.types.payment_credential_provider_configuration.PaymentCredentialProviderConfiguration"


class CredentialsProviderConfigurationStripeMember(TypedDict, closed=True):
    stripe: "capo_bedrock_agentcore_control.types.payment_credential_provider_configuration.PaymentCredentialProviderConfiguration"


class CredentialsProviderConfigurationPayPalMember(TypedDict, closed=True):
    payPal: "capo_bedrock_agentcore_control.types.payment_credential_provider_configuration.PaymentCredentialProviderConfiguration"


class CredentialsProviderConfigurationAmazonPayMember(TypedDict, closed=True):
    amazonPay: "capo_bedrock_agentcore_control.types.payment_credential_provider_configuration.PaymentCredentialProviderConfiguration"


class CredentialsProviderConfigurationAwsBillingMember(TypedDict, closed=True):
    awsBilling: "capo_bedrock_agentcore_control.types.aws_billing_connector_configuration.AwsBillingConnectorConfiguration"


CredentialsProviderConfiguration: TypeAlias = (
    CredentialsProviderConfigurationCoinbaseCDPMember
    | CredentialsProviderConfigurationStripePrivyMember
    | CredentialsProviderConfigurationStripeMember
    | CredentialsProviderConfigurationPayPalMember
    | CredentialsProviderConfigurationAmazonPayMember
    | CredentialsProviderConfigurationAwsBillingMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: CredentialsProviderConfiguration) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"CredentialsProviderConfiguration: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "coinbaseCDP" in value:
        import capo_bedrock_agentcore_control.types.payment_credential_provider_configuration

        return {
            "coinbaseCDP": capo_bedrock_agentcore_control.types.payment_credential_provider_configuration._serialize_json(
                value["coinbaseCDP"]
            )
        }
    elif "stripePrivy" in value:
        import capo_bedrock_agentcore_control.types.payment_credential_provider_configuration

        return {
            "stripePrivy": capo_bedrock_agentcore_control.types.payment_credential_provider_configuration._serialize_json(
                value["stripePrivy"]
            )
        }
    elif "stripe" in value:
        import capo_bedrock_agentcore_control.types.payment_credential_provider_configuration

        return {
            "stripe": capo_bedrock_agentcore_control.types.payment_credential_provider_configuration._serialize_json(
                value["stripe"]
            )
        }
    elif "payPal" in value:
        import capo_bedrock_agentcore_control.types.payment_credential_provider_configuration

        return {
            "payPal": capo_bedrock_agentcore_control.types.payment_credential_provider_configuration._serialize_json(
                value["payPal"]
            )
        }
    elif "amazonPay" in value:
        import capo_bedrock_agentcore_control.types.payment_credential_provider_configuration

        return {
            "amazonPay": capo_bedrock_agentcore_control.types.payment_credential_provider_configuration._serialize_json(
                value["amazonPay"]
            )
        }
    elif "awsBilling" in value:
        import capo_bedrock_agentcore_control.types.aws_billing_connector_configuration

        return {
            "awsBilling": capo_bedrock_agentcore_control.types.aws_billing_connector_configuration._serialize_json(
                value["awsBilling"]
            )
        }
    else:
        raise SerializationError("CredentialsProviderConfiguration: no variant present")


def _deserialize_json(data: dict) -> CredentialsProviderConfiguration:
    if data.get("coinbaseCDP") is not None:
        import capo_bedrock_agentcore_control.types.payment_credential_provider_configuration

        return {
            "coinbaseCDP": capo_bedrock_agentcore_control.types.payment_credential_provider_configuration._deserialize_json(
                data["coinbaseCDP"]
            )
        }
    elif data.get("stripePrivy") is not None:
        import capo_bedrock_agentcore_control.types.payment_credential_provider_configuration

        return {
            "stripePrivy": capo_bedrock_agentcore_control.types.payment_credential_provider_configuration._deserialize_json(
                data["stripePrivy"]
            )
        }
    elif data.get("stripe") is not None:
        import capo_bedrock_agentcore_control.types.payment_credential_provider_configuration

        return {
            "stripe": capo_bedrock_agentcore_control.types.payment_credential_provider_configuration._deserialize_json(
                data["stripe"]
            )
        }
    elif data.get("payPal") is not None:
        import capo_bedrock_agentcore_control.types.payment_credential_provider_configuration

        return {
            "payPal": capo_bedrock_agentcore_control.types.payment_credential_provider_configuration._deserialize_json(
                data["payPal"]
            )
        }
    elif data.get("amazonPay") is not None:
        import capo_bedrock_agentcore_control.types.payment_credential_provider_configuration

        return {
            "amazonPay": capo_bedrock_agentcore_control.types.payment_credential_provider_configuration._deserialize_json(
                data["amazonPay"]
            )
        }
    elif data.get("awsBilling") is not None:
        import capo_bedrock_agentcore_control.types.aws_billing_connector_configuration

        return {
            "awsBilling": capo_bedrock_agentcore_control.types.aws_billing_connector_configuration._deserialize_json(
                data["awsBilling"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "CredentialsProviderConfiguration: no recognized variant key"
        )
