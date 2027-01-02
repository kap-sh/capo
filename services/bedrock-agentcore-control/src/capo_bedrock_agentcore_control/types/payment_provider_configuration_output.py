"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#PaymentProviderConfigurationOutput``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore_control.errors import (
    DeserializationError,
)
from capo_bedrock_agentcore_control.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.amazon_pay_configuration_output
    import capo_bedrock_agentcore_control.types.coinbase_cdp_configuration_output
    import capo_bedrock_agentcore_control.types.pay_pal_configuration_output
    import capo_bedrock_agentcore_control.types.stripe_configuration_output
    import capo_bedrock_agentcore_control.types.stripe_privy_configuration_output


class PaymentProviderConfigurationOutputCoinbaseCdpConfigurationMember(
    TypedDict, closed=True
):
    coinbaseCdpConfiguration: "capo_bedrock_agentcore_control.types.coinbase_cdp_configuration_output.CoinbaseCdpConfigurationOutput"


class PaymentProviderConfigurationOutputStripePrivyConfigurationMember(
    TypedDict, closed=True
):
    stripePrivyConfiguration: "capo_bedrock_agentcore_control.types.stripe_privy_configuration_output.StripePrivyConfigurationOutput"


class PaymentProviderConfigurationOutputStripeConfigurationMember(
    TypedDict, closed=True
):
    stripeConfiguration: "capo_bedrock_agentcore_control.types.stripe_configuration_output.StripeConfigurationOutput"


class PaymentProviderConfigurationOutputPayPalConfigurationMember(
    TypedDict, closed=True
):
    payPalConfiguration: "capo_bedrock_agentcore_control.types.pay_pal_configuration_output.PayPalConfigurationOutput"


class PaymentProviderConfigurationOutputAmazonPayConfigurationMember(
    TypedDict, closed=True
):
    amazonPayConfiguration: "capo_bedrock_agentcore_control.types.amazon_pay_configuration_output.AmazonPayConfigurationOutput"


PaymentProviderConfigurationOutput: TypeAlias = (
    PaymentProviderConfigurationOutputCoinbaseCdpConfigurationMember
    | PaymentProviderConfigurationOutputStripePrivyConfigurationMember
    | PaymentProviderConfigurationOutputStripeConfigurationMember
    | PaymentProviderConfigurationOutputPayPalConfigurationMember
    | PaymentProviderConfigurationOutputAmazonPayConfigurationMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PaymentProviderConfigurationOutput:
    if data.get("coinbaseCdpConfiguration") is not None:
        import capo_bedrock_agentcore_control.types.coinbase_cdp_configuration_output

        return {
            "coinbaseCdpConfiguration": capo_bedrock_agentcore_control.types.coinbase_cdp_configuration_output._deserialize_json(
                data["coinbaseCdpConfiguration"]
            )
        }
    elif data.get("stripePrivyConfiguration") is not None:
        import capo_bedrock_agentcore_control.types.stripe_privy_configuration_output

        return {
            "stripePrivyConfiguration": capo_bedrock_agentcore_control.types.stripe_privy_configuration_output._deserialize_json(
                data["stripePrivyConfiguration"]
            )
        }
    elif data.get("stripeConfiguration") is not None:
        import capo_bedrock_agentcore_control.types.stripe_configuration_output

        return {
            "stripeConfiguration": capo_bedrock_agentcore_control.types.stripe_configuration_output._deserialize_json(
                data["stripeConfiguration"]
            )
        }
    elif data.get("payPalConfiguration") is not None:
        import capo_bedrock_agentcore_control.types.pay_pal_configuration_output

        return {
            "payPalConfiguration": capo_bedrock_agentcore_control.types.pay_pal_configuration_output._deserialize_json(
                data["payPalConfiguration"]
            )
        }
    elif data.get("amazonPayConfiguration") is not None:
        import capo_bedrock_agentcore_control.types.amazon_pay_configuration_output

        return {
            "amazonPayConfiguration": capo_bedrock_agentcore_control.types.amazon_pay_configuration_output._deserialize_json(
                data["amazonPayConfiguration"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "PaymentProviderConfigurationOutput: no recognized variant key"
        )
