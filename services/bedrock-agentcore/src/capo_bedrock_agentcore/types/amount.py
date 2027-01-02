"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#Amount``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.amount_value
    import capo_bedrock_agentcore.types.currency


class Amount(TypedDict, closed=True):
    value: "capo_bedrock_agentcore.types.amount_value.AmountValue"
    """<p>The numeric value of the amount.</p>"""
    currency: "capo_bedrock_agentcore.types.currency.Currency"
    """<p>The currency code for the amount.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Amount) -> dict:
    out: dict = {}
    out["value"] = value["value"]
    import capo_bedrock_agentcore.types.currency

    out["currency"] = capo_bedrock_agentcore.types.currency._serialize_json(
        value["currency"]
    )
    return out


def _deserialize_json(data: dict) -> Amount:
    out: Amount = {}  # type: ignore[typeddict-item]
    if data.get("value") is not None:
        out["value"] = data["value"]
    else:
        out["value"] = ""
    if data.get("currency") is not None:
        import capo_bedrock_agentcore.types.currency

        out["currency"] = capo_bedrock_agentcore.types.currency._deserialize_json(
            data["currency"]
        )
    else:
        import typing

        out["currency"] = typing.cast(
            "capo_bedrock_agentcore.types.currency.Currency", ""
        )
    return out
