"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#PaymentOutput``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore.errors import DeserializationError, SerializationError
from capo_bedrock_agentcore.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.aws_billing_x402_payment_output
    import capo_bedrock_agentcore.types.crypto_x402_payment_output
    import capo_bedrock_agentcore.types.mpp_payment_output


class PaymentOutputCryptoX402Member(TypedDict, closed=True):
    cryptoX402: "capo_bedrock_agentcore.types.crypto_x402_payment_output.CryptoX402PaymentOutput"


class PaymentOutputMppMember(TypedDict, closed=True):
    mpp: "capo_bedrock_agentcore.types.mpp_payment_output.MppPaymentOutput"


class PaymentOutputAwsBillingX402Member(TypedDict, closed=True):
    awsBillingX402: "capo_bedrock_agentcore.types.aws_billing_x402_payment_output.AwsBillingX402PaymentOutput"


PaymentOutput: TypeAlias = (
    PaymentOutputCryptoX402Member
    | PaymentOutputMppMember
    | PaymentOutputAwsBillingX402Member
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def serialize_json(value: PaymentOutput) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"PaymentOutput: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "cryptoX402" in value:
        import capo_bedrock_agentcore.types.crypto_x402_payment_output

        return {
            "cryptoX402": capo_bedrock_agentcore.types.crypto_x402_payment_output.serialize_json(
                value["cryptoX402"]
            )
        }
    elif "mpp" in value:
        import capo_bedrock_agentcore.types.mpp_payment_output

        return {
            "mpp": capo_bedrock_agentcore.types.mpp_payment_output.serialize_json(
                value["mpp"]
            )
        }
    elif "awsBillingX402" in value:
        import capo_bedrock_agentcore.types.aws_billing_x402_payment_output

        return {
            "awsBillingX402": capo_bedrock_agentcore.types.aws_billing_x402_payment_output.serialize_json(
                value["awsBillingX402"]
            )
        }
    else:
        raise SerializationError("PaymentOutput: no variant present")


def deserialize_json(data: dict) -> PaymentOutput:
    if data.get("cryptoX402") is not None:
        import capo_bedrock_agentcore.types.crypto_x402_payment_output

        return {
            "cryptoX402": capo_bedrock_agentcore.types.crypto_x402_payment_output.deserialize_json(
                data["cryptoX402"]
            )
        }
    elif data.get("mpp") is not None:
        import capo_bedrock_agentcore.types.mpp_payment_output

        return {
            "mpp": capo_bedrock_agentcore.types.mpp_payment_output.deserialize_json(
                data["mpp"]
            )
        }
    elif data.get("awsBillingX402") is not None:
        import capo_bedrock_agentcore.types.aws_billing_x402_payment_output

        return {
            "awsBillingX402": capo_bedrock_agentcore.types.aws_billing_x402_payment_output.deserialize_json(
                data["awsBillingX402"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("PaymentOutput: no recognized variant key")


def redact_sensitive(value: PaymentOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "cryptoX402" in value:
        import capo_bedrock_agentcore.types.crypto_x402_payment_output

        out["cryptoX402"] = (
            capo_bedrock_agentcore.types.crypto_x402_payment_output.redact_sensitive(
                value["cryptoX402"]
            )
        )
    if "mpp" in value:
        import capo_bedrock_agentcore.types.mpp_payment_output

        out["mpp"] = capo_bedrock_agentcore.types.mpp_payment_output.redact_sensitive(
            value["mpp"]
        )
    if "awsBillingX402" in value:
        import capo_bedrock_agentcore.types.aws_billing_x402_payment_output

        out["awsBillingX402"] = (
            capo_bedrock_agentcore.types.aws_billing_x402_payment_output.redact_sensitive(
                value["awsBillingX402"]
            )
        )
    return out
