"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#PaymentInput``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore.errors import SerializationError
from capo_bedrock_agentcore.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.aws_billing_x402_payment_input
    import capo_bedrock_agentcore.types.crypto_x402_payment_input
    import capo_bedrock_agentcore.types.mpp_payment_input


class PaymentInputCryptoX402Member(TypedDict, closed=True):
    cryptoX402: (
        "capo_bedrock_agentcore.types.crypto_x402_payment_input.CryptoX402PaymentInput"
    )


class PaymentInputMppMember(TypedDict, closed=True):
    mpp: "capo_bedrock_agentcore.types.mpp_payment_input.MppPaymentInput"


class PaymentInputAwsBillingX402Member(TypedDict, closed=True):
    awsBillingX402: "capo_bedrock_agentcore.types.aws_billing_x402_payment_input.AwsBillingX402PaymentInput"


PaymentInput: TypeAlias = (
    PaymentInputCryptoX402Member
    | PaymentInputMppMember
    | PaymentInputAwsBillingX402Member
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: PaymentInput) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"PaymentInput: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "cryptoX402" in value:
        import capo_bedrock_agentcore.types.crypto_x402_payment_input

        return {
            "cryptoX402": capo_bedrock_agentcore.types.crypto_x402_payment_input._serialize_json(
                value["cryptoX402"]
            )
        }
    elif "mpp" in value:
        import capo_bedrock_agentcore.types.mpp_payment_input

        return {
            "mpp": capo_bedrock_agentcore.types.mpp_payment_input._serialize_json(
                value["mpp"]
            )
        }
    elif "awsBillingX402" in value:
        import capo_bedrock_agentcore.types.aws_billing_x402_payment_input

        return {
            "awsBillingX402": capo_bedrock_agentcore.types.aws_billing_x402_payment_input._serialize_json(
                value["awsBillingX402"]
            )
        }
    else:
        raise SerializationError("PaymentInput: no variant present")


def _redact_sensitive(value: PaymentInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "cryptoX402" in value:
        import capo_bedrock_agentcore.types.crypto_x402_payment_input

        out["cryptoX402"] = (
            capo_bedrock_agentcore.types.crypto_x402_payment_input._redact_sensitive(
                value["cryptoX402"]
            )
        )
    if "awsBillingX402" in value:
        import capo_bedrock_agentcore.types.aws_billing_x402_payment_input

        out["awsBillingX402"] = (
            capo_bedrock_agentcore.types.aws_billing_x402_payment_input._redact_sensitive(
                value["awsBillingX402"]
            )
        )
    return out
