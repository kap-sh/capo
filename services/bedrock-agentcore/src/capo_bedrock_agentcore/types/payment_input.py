"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#PaymentInput``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore.errors import DeserializationError, SerializationError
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
def serialize_json(value: PaymentInput) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"PaymentInput: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "cryptoX402" in value:
        import capo_bedrock_agentcore.types.crypto_x402_payment_input

        return {
            "cryptoX402": capo_bedrock_agentcore.types.crypto_x402_payment_input.serialize_json(
                value["cryptoX402"]
            )
        }
    elif "mpp" in value:
        import capo_bedrock_agentcore.types.mpp_payment_input

        return {
            "mpp": capo_bedrock_agentcore.types.mpp_payment_input.serialize_json(
                value["mpp"]
            )
        }
    elif "awsBillingX402" in value:
        import capo_bedrock_agentcore.types.aws_billing_x402_payment_input

        return {
            "awsBillingX402": capo_bedrock_agentcore.types.aws_billing_x402_payment_input.serialize_json(
                value["awsBillingX402"]
            )
        }
    else:
        raise SerializationError("PaymentInput: no variant present")


def deserialize_json(data: dict) -> PaymentInput:
    if data.get("cryptoX402") is not None:
        import capo_bedrock_agentcore.types.crypto_x402_payment_input

        return {
            "cryptoX402": capo_bedrock_agentcore.types.crypto_x402_payment_input.deserialize_json(
                data["cryptoX402"]
            )
        }
    elif data.get("mpp") is not None:
        import capo_bedrock_agentcore.types.mpp_payment_input

        return {
            "mpp": capo_bedrock_agentcore.types.mpp_payment_input.deserialize_json(
                data["mpp"]
            )
        }
    elif data.get("awsBillingX402") is not None:
        import capo_bedrock_agentcore.types.aws_billing_x402_payment_input

        return {
            "awsBillingX402": capo_bedrock_agentcore.types.aws_billing_x402_payment_input.deserialize_json(
                data["awsBillingX402"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("PaymentInput: no recognized variant key")


def redact_sensitive(value: PaymentInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "cryptoX402" in value:
        import capo_bedrock_agentcore.types.crypto_x402_payment_input

        out["cryptoX402"] = (
            capo_bedrock_agentcore.types.crypto_x402_payment_input.redact_sensitive(
                value["cryptoX402"]
            )
        )
    if "awsBillingX402" in value:
        import capo_bedrock_agentcore.types.aws_billing_x402_payment_input

        out["awsBillingX402"] = (
            capo_bedrock_agentcore.types.aws_billing_x402_payment_input.redact_sensitive(
                value["awsBillingX402"]
            )
        )
    return out
