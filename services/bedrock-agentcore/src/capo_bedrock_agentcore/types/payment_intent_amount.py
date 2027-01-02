"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#PaymentIntentAmount``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.amount_value
    import capo_bedrock_agentcore.types.payment_intent_currency


class PaymentIntentAmount(TypedDict, closed=True):
    value: "capo_bedrock_agentcore.types.amount_value.AmountValue"
    """<p>The numeric value of the amount.</p>"""
    currency: (
        "capo_bedrock_agentcore.types.payment_intent_currency.PaymentIntentCurrency"
    )
    """<p>The currency of the amount. Valid values:</p> <ul> <li> <p> <code>USD</code> - US dollar.</p> </li> <li> <p> <code>EUR</code> - Euro.</p> </li> </ul>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PaymentIntentAmount) -> dict:
    out: dict = {}
    out["value"] = value["value"]
    import capo_bedrock_agentcore.types.payment_intent_currency

    out["currency"] = (
        capo_bedrock_agentcore.types.payment_intent_currency._serialize_json(
            value["currency"]
        )
    )
    return out


def _deserialize_json(data: dict) -> PaymentIntentAmount:
    out: PaymentIntentAmount = {}  # type: ignore[typeddict-item]
    if data.get("value") is not None:
        out["value"] = data["value"]
    else:
        out["value"] = ""
    if data.get("currency") is not None:
        import capo_bedrock_agentcore.types.payment_intent_currency

        out["currency"] = (
            capo_bedrock_agentcore.types.payment_intent_currency._deserialize_json(
                data["currency"]
            )
        )
    else:
        import typing

        out["currency"] = typing.cast(
            "capo_bedrock_agentcore.types.payment_intent_currency.PaymentIntentCurrency",
            "",
        )
    return out
