"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#PaymentProviderConfigurationInput``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore_control.errors import (
    SerializationError,
)
from capo_bedrock_agentcore_control.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.amazon_pay_configuration_input
    import capo_bedrock_agentcore_control.types.coinbase_cdp_configuration_input
    import capo_bedrock_agentcore_control.types.pay_pal_configuration_input
    import capo_bedrock_agentcore_control.types.stripe_configuration_input
    import capo_bedrock_agentcore_control.types.stripe_privy_configuration_input


class PaymentProviderConfigurationInputCoinbaseCdpConfigurationMember(
    TypedDict, closed=True
):
    coinbaseCdpConfiguration: "capo_bedrock_agentcore_control.types.coinbase_cdp_configuration_input.CoinbaseCdpConfigurationInput"


class PaymentProviderConfigurationInputStripePrivyConfigurationMember(
    TypedDict, closed=True
):
    stripePrivyConfiguration: "capo_bedrock_agentcore_control.types.stripe_privy_configuration_input.StripePrivyConfigurationInput"


class PaymentProviderConfigurationInputStripeConfigurationMember(
    TypedDict, closed=True
):
    stripeConfiguration: "capo_bedrock_agentcore_control.types.stripe_configuration_input.StripeConfigurationInput"


class PaymentProviderConfigurationInputPayPalConfigurationMember(
    TypedDict, closed=True
):
    payPalConfiguration: "capo_bedrock_agentcore_control.types.pay_pal_configuration_input.PayPalConfigurationInput"


class PaymentProviderConfigurationInputAmazonPayConfigurationMember(
    TypedDict, closed=True
):
    amazonPayConfiguration: "capo_bedrock_agentcore_control.types.amazon_pay_configuration_input.AmazonPayConfigurationInput"


PaymentProviderConfigurationInput: TypeAlias = (
    PaymentProviderConfigurationInputCoinbaseCdpConfigurationMember
    | PaymentProviderConfigurationInputStripePrivyConfigurationMember
    | PaymentProviderConfigurationInputStripeConfigurationMember
    | PaymentProviderConfigurationInputPayPalConfigurationMember
    | PaymentProviderConfigurationInputAmazonPayConfigurationMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: PaymentProviderConfigurationInput) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"PaymentProviderConfigurationInput: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "coinbaseCdpConfiguration" in value:
        import capo_bedrock_agentcore_control.types.coinbase_cdp_configuration_input

        return {
            "coinbaseCdpConfiguration": capo_bedrock_agentcore_control.types.coinbase_cdp_configuration_input._serialize_json(
                value["coinbaseCdpConfiguration"]
            )
        }
    elif "stripePrivyConfiguration" in value:
        import capo_bedrock_agentcore_control.types.stripe_privy_configuration_input

        return {
            "stripePrivyConfiguration": capo_bedrock_agentcore_control.types.stripe_privy_configuration_input._serialize_json(
                value["stripePrivyConfiguration"]
            )
        }
    elif "stripeConfiguration" in value:
        import capo_bedrock_agentcore_control.types.stripe_configuration_input

        return {
            "stripeConfiguration": capo_bedrock_agentcore_control.types.stripe_configuration_input._serialize_json(
                value["stripeConfiguration"]
            )
        }
    elif "payPalConfiguration" in value:
        import capo_bedrock_agentcore_control.types.pay_pal_configuration_input

        return {
            "payPalConfiguration": capo_bedrock_agentcore_control.types.pay_pal_configuration_input._serialize_json(
                value["payPalConfiguration"]
            )
        }
    elif "amazonPayConfiguration" in value:
        import capo_bedrock_agentcore_control.types.amazon_pay_configuration_input

        return {
            "amazonPayConfiguration": capo_bedrock_agentcore_control.types.amazon_pay_configuration_input._serialize_json(
                value["amazonPayConfiguration"]
            )
        }
    else:
        raise SerializationError(
            "PaymentProviderConfigurationInput: no variant present"
        )


def _redact_sensitive(value: PaymentProviderConfigurationInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "coinbaseCdpConfiguration" in value:
        import capo_bedrock_agentcore_control.types.coinbase_cdp_configuration_input

        out["coinbaseCdpConfiguration"] = (
            capo_bedrock_agentcore_control.types.coinbase_cdp_configuration_input._redact_sensitive(
                value["coinbaseCdpConfiguration"]
            )
        )
    if "stripePrivyConfiguration" in value:
        import capo_bedrock_agentcore_control.types.stripe_privy_configuration_input

        out["stripePrivyConfiguration"] = (
            capo_bedrock_agentcore_control.types.stripe_privy_configuration_input._redact_sensitive(
                value["stripePrivyConfiguration"]
            )
        )
    if "stripeConfiguration" in value:
        import capo_bedrock_agentcore_control.types.stripe_configuration_input

        out["stripeConfiguration"] = (
            capo_bedrock_agentcore_control.types.stripe_configuration_input._redact_sensitive(
                value["stripeConfiguration"]
            )
        )
    if "payPalConfiguration" in value:
        import capo_bedrock_agentcore_control.types.pay_pal_configuration_input

        out["payPalConfiguration"] = (
            capo_bedrock_agentcore_control.types.pay_pal_configuration_input._redact_sensitive(
                value["payPalConfiguration"]
            )
        )
    if "amazonPayConfiguration" in value:
        import capo_bedrock_agentcore_control.types.amazon_pay_configuration_input

        out["amazonPayConfiguration"] = (
            capo_bedrock_agentcore_control.types.amazon_pay_configuration_input._redact_sensitive(
                value["amazonPayConfiguration"]
            )
        )
    return out
