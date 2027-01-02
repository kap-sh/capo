"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#PaymentTokenRequestInput``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore.errors import SerializationError
from capo_bedrock_agentcore.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.coinbase_cdp_token_request_input
    import capo_bedrock_agentcore.types.pay_pal_token_request_input
    import capo_bedrock_agentcore.types.stripe_privy_token_request_input
    import capo_bedrock_agentcore.types.stripe_token_request_input


class PaymentTokenRequestInputCoinbaseCdpTokenRequestMember(TypedDict, closed=True):
    coinbaseCdpTokenRequest: "capo_bedrock_agentcore.types.coinbase_cdp_token_request_input.CoinbaseCdpTokenRequestInput"


class PaymentTokenRequestInputStripePrivyTokenRequestMember(TypedDict, closed=True):
    stripePrivyTokenRequest: "capo_bedrock_agentcore.types.stripe_privy_token_request_input.StripePrivyTokenRequestInput"


class PaymentTokenRequestInputStripeTokenRequestMember(TypedDict, closed=True):
    stripeTokenRequest: "capo_bedrock_agentcore.types.stripe_token_request_input.StripeTokenRequestInput"


class PaymentTokenRequestInputPayPalTokenRequestMember(TypedDict, closed=True):
    payPalTokenRequest: "capo_bedrock_agentcore.types.pay_pal_token_request_input.PayPalTokenRequestInput"


PaymentTokenRequestInput: TypeAlias = (
    PaymentTokenRequestInputCoinbaseCdpTokenRequestMember
    | PaymentTokenRequestInputStripePrivyTokenRequestMember
    | PaymentTokenRequestInputStripeTokenRequestMember
    | PaymentTokenRequestInputPayPalTokenRequestMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: PaymentTokenRequestInput) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"PaymentTokenRequestInput: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "coinbaseCdpTokenRequest" in value:
        import capo_bedrock_agentcore.types.coinbase_cdp_token_request_input

        return {
            "coinbaseCdpTokenRequest": capo_bedrock_agentcore.types.coinbase_cdp_token_request_input._serialize_json(
                value["coinbaseCdpTokenRequest"]
            )
        }
    elif "stripePrivyTokenRequest" in value:
        import capo_bedrock_agentcore.types.stripe_privy_token_request_input

        return {
            "stripePrivyTokenRequest": capo_bedrock_agentcore.types.stripe_privy_token_request_input._serialize_json(
                value["stripePrivyTokenRequest"]
            )
        }
    elif "stripeTokenRequest" in value:
        import capo_bedrock_agentcore.types.stripe_token_request_input

        return {
            "stripeTokenRequest": capo_bedrock_agentcore.types.stripe_token_request_input._serialize_json(
                value["stripeTokenRequest"]
            )
        }
    elif "payPalTokenRequest" in value:
        import capo_bedrock_agentcore.types.pay_pal_token_request_input

        return {
            "payPalTokenRequest": capo_bedrock_agentcore.types.pay_pal_token_request_input._serialize_json(
                value["payPalTokenRequest"]
            )
        }
    else:
        raise SerializationError("PaymentTokenRequestInput: no variant present")


def _redact_sensitive(value: PaymentTokenRequestInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "stripePrivyTokenRequest" in value:
        import capo_bedrock_agentcore.types.stripe_privy_token_request_input

        out["stripePrivyTokenRequest"] = (
            capo_bedrock_agentcore.types.stripe_privy_token_request_input._redact_sensitive(
                value["stripePrivyTokenRequest"]
            )
        )
    return out
