"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#PaymentProviderConfigurationInput``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore_control.errors import (
    DeserializationError,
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
def serialize_json(value: PaymentProviderConfigurationInput) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"PaymentProviderConfigurationInput: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "coinbaseCdpConfiguration" in value:
        import capo_bedrock_agentcore_control.types.coinbase_cdp_configuration_input

        return {
            "coinbaseCdpConfiguration": capo_bedrock_agentcore_control.types.coinbase_cdp_configuration_input.serialize_json(
                value["coinbaseCdpConfiguration"]
            )
        }
    elif "stripePrivyConfiguration" in value:
        import capo_bedrock_agentcore_control.types.stripe_privy_configuration_input

        return {
            "stripePrivyConfiguration": capo_bedrock_agentcore_control.types.stripe_privy_configuration_input.serialize_json(
                value["stripePrivyConfiguration"]
            )
        }
    elif "stripeConfiguration" in value:
        import capo_bedrock_agentcore_control.types.stripe_configuration_input

        return {
            "stripeConfiguration": capo_bedrock_agentcore_control.types.stripe_configuration_input.serialize_json(
                value["stripeConfiguration"]
            )
        }
    elif "payPalConfiguration" in value:
        import capo_bedrock_agentcore_control.types.pay_pal_configuration_input

        return {
            "payPalConfiguration": capo_bedrock_agentcore_control.types.pay_pal_configuration_input.serialize_json(
                value["payPalConfiguration"]
            )
        }
    elif "amazonPayConfiguration" in value:
        import capo_bedrock_agentcore_control.types.amazon_pay_configuration_input

        return {
            "amazonPayConfiguration": capo_bedrock_agentcore_control.types.amazon_pay_configuration_input.serialize_json(
                value["amazonPayConfiguration"]
            )
        }
    else:
        raise SerializationError(
            "PaymentProviderConfigurationInput: no variant present"
        )


def deserialize_json(data: dict) -> PaymentProviderConfigurationInput:
    if data.get("coinbaseCdpConfiguration") is not None:
        import capo_bedrock_agentcore_control.types.coinbase_cdp_configuration_input

        return {
            "coinbaseCdpConfiguration": capo_bedrock_agentcore_control.types.coinbase_cdp_configuration_input.deserialize_json(
                data["coinbaseCdpConfiguration"]
            )
        }
    elif data.get("stripePrivyConfiguration") is not None:
        import capo_bedrock_agentcore_control.types.stripe_privy_configuration_input

        return {
            "stripePrivyConfiguration": capo_bedrock_agentcore_control.types.stripe_privy_configuration_input.deserialize_json(
                data["stripePrivyConfiguration"]
            )
        }
    elif data.get("stripeConfiguration") is not None:
        import capo_bedrock_agentcore_control.types.stripe_configuration_input

        return {
            "stripeConfiguration": capo_bedrock_agentcore_control.types.stripe_configuration_input.deserialize_json(
                data["stripeConfiguration"]
            )
        }
    elif data.get("payPalConfiguration") is not None:
        import capo_bedrock_agentcore_control.types.pay_pal_configuration_input

        return {
            "payPalConfiguration": capo_bedrock_agentcore_control.types.pay_pal_configuration_input.deserialize_json(
                data["payPalConfiguration"]
            )
        }
    elif data.get("amazonPayConfiguration") is not None:
        import capo_bedrock_agentcore_control.types.amazon_pay_configuration_input

        return {
            "amazonPayConfiguration": capo_bedrock_agentcore_control.types.amazon_pay_configuration_input.deserialize_json(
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
            "PaymentProviderConfigurationInput: no recognized variant key"
        )


def redact_sensitive(value: PaymentProviderConfigurationInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "coinbaseCdpConfiguration" in value:
        import capo_bedrock_agentcore_control.types.coinbase_cdp_configuration_input

        out["coinbaseCdpConfiguration"] = (
            capo_bedrock_agentcore_control.types.coinbase_cdp_configuration_input.redact_sensitive(
                value["coinbaseCdpConfiguration"]
            )
        )
    if "stripePrivyConfiguration" in value:
        import capo_bedrock_agentcore_control.types.stripe_privy_configuration_input

        out["stripePrivyConfiguration"] = (
            capo_bedrock_agentcore_control.types.stripe_privy_configuration_input.redact_sensitive(
                value["stripePrivyConfiguration"]
            )
        )
    if "stripeConfiguration" in value:
        import capo_bedrock_agentcore_control.types.stripe_configuration_input

        out["stripeConfiguration"] = (
            capo_bedrock_agentcore_control.types.stripe_configuration_input.redact_sensitive(
                value["stripeConfiguration"]
            )
        )
    if "payPalConfiguration" in value:
        import capo_bedrock_agentcore_control.types.pay_pal_configuration_input

        out["payPalConfiguration"] = (
            capo_bedrock_agentcore_control.types.pay_pal_configuration_input.redact_sensitive(
                value["payPalConfiguration"]
            )
        )
    if "amazonPayConfiguration" in value:
        import capo_bedrock_agentcore_control.types.amazon_pay_configuration_input

        out["amazonPayConfiguration"] = (
            capo_bedrock_agentcore_control.types.amazon_pay_configuration_input.redact_sensitive(
                value["amazonPayConfiguration"]
            )
        )
    return out
